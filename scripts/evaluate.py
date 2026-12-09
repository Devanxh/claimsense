#!/usr/bin/env python3
"""Field-level benchmark for ClaimSense.

Usage:
  python3 scripts/evaluate.py --gold data/test/gold.jsonl --pred results/base.jsonl [--pred results/tuned.jsonl ...]

gold.jsonl : one row per doc: {"id": str, "document": str, "gold": {...schema object...}}
pred.jsonl : one row per doc: {"id": str, "output": str}   (raw model text; JSON is parsed here)

Metrics (stdlib only):
  json_valid        share of outputs that parse to a JSON object
  micro_f1          F1 over every stated fact (scalar fields + list items)
  scalar_accuracy   share of scalar fields exactly right, nulls included
  hallucination     share of gold-null scalar fields the model filled in
  per-field and per-language / per-document-type breakdowns
"""
import argparse
import json
import re
import sys
import unicodedata
from collections import defaultdict
from datetime import datetime

SCALARS = [
    "document_type", "language", "patient.name", "patient.age", "patient.gender",
    "hospital.name", "hospital.city", "policy_number", "claim_number",
    "admission_date", "discharge_date", "total_amount", "discount", "net_payable", "currency",
]
NUMERIC = {"patient.age", "total_amount", "discount", "net_payable"}
DATES = {"admission_date", "discharge_date"}
IDS = {"policy_number", "claim_number"}
FUZZY_TEXT = {"patient.name", "hospital.name", "hospital.city"}


# ---------- parsing & normalisation ----------

def parse_output(text):
    """Pull the first JSON object out of raw model text (handles ```json fences and chatter)."""
    if isinstance(text, dict):
        return text
    if not isinstance(text, str):
        return None
    text = re.sub(r"```(?:json)?", "", text)
    start = text.find("{")
    while start != -1:
        depth, in_str, esc = 0, False, False
        for i in range(start, len(text)):
            c = text[i]
            if in_str:
                if esc:
                    esc = False
                elif c == "\\":
                    esc = True
                elif c == '"':
                    in_str = False
            elif c == '"':
                in_str = True
            elif c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
                if depth == 0:
                    try:
                        obj = json.loads(text[start:i + 1])
                        return obj if isinstance(obj, dict) else None
                    except json.JSONDecodeError:
                        break
        start = text.find("{", start + 1)
    return None


def get(obj, path):
    for key in path.split("."):
        if not isinstance(obj, dict):
            return None
        obj = obj.get(key)
    return obj


def norm_text(s):
    s = unicodedata.normalize("NFKC", str(s)).lower()
    s = re.sub(r"\b(dr|mr|mrs|ms|shri|smt|kumari)\b\.?", " ", s)
    s = re.sub(r"[^\w\s]", " ", s)
    return " ".join(s.split())


def tokens(s):
    return set(norm_text(s).split())


def jaccard(a, b):
    ta, tb = tokens(a), tokens(b)
    if not ta and not tb:
        return 1.0
    return len(ta & tb) / max(1, len(ta | tb))


def to_number(v):
    if v is None or isinstance(v, bool):
        return None
    if isinstance(v, (int, float)):
        return float(v)
    s = re.sub(r"(rs\.?|inr|₹|/-|,|\s)", "", str(v).lower())
    try:
        return float(s)
    except ValueError:
        return None


def to_date(v):
    if not v:
        return None
    s = str(v).strip()
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y", "%d.%m.%Y", "%d-%b-%y", "%d-%b-%Y", "%d %b %Y"):
        try:
            return datetime.strptime(s, fmt).date().isoformat()
        except ValueError:
            pass
    return s


def is_null(v):
    return v is None or (isinstance(v, str) and v.strip().lower() in ("", "null", "none", "n/a", "na"))


def scalar_equal(field, gold, pred):
    if is_null(gold) or is_null(pred):
        return is_null(gold) and is_null(pred)
    if field in NUMERIC:
        g, p = to_number(gold), to_number(pred)
        return g is not None and p is not None and abs(g - p) <= max(1.0, 0.005 * abs(g))
    if field in DATES:
        return to_date(gold) == to_date(pred)
    if field in IDS:
        return re.sub(r"[\s\-/]", "", str(gold)).upper() == re.sub(r"[\s\-/]", "", str(pred)).upper()
    if field in FUZZY_TEXT:
        return jaccard(gold, pred) >= 0.6
    return norm_text(gold) == norm_text(pred)


# ---------- list matching ----------

def match_lists(gold_items, pred_items, same):
    """Greedy one-to-one matching. Returns (tp, fp, fn)."""
    gold_items = list(gold_items or [])
    pred_items = list(pred_items or [])
    used = set()
    tp = 0
    for g in gold_items:
        for j, p in enumerate(pred_items):
            if j not in used and same(g, p):
                used.add(j)
                tp += 1
                break
    return tp, len(pred_items) - tp, len(gold_items) - tp


# Common Indian clinical abbreviations, expanded before comparing free-text names.
ABBREV = {
    "lscs": "lower segment caesarean section", "orif": "open reduction internal fixation",
    "crif": "closed reduction internal fixation", "pcnl": "percutaneous nephrolithotomy",
    "ursl": "ureteroscopic lithotripsy", "ptca": "percutaneous transluminal coronary angioplasty",
    "cag": "coronary angiography", "copd": "chronic obstructive pulmonary disease",
    "dm": "diabetes mellitus", "t2dm": "type 2 diabetes mellitus", "iol": "intraocular lens",
    "phaco": "phacoemulsification", "des": "drug eluting stent", "lad": "left anterior descending",
    "stemi": "st elevation myocardial infarction", "mi": "myocardial infarction",
    "htn": "hypertension", "uti": "urinary tract infection", "re": "right eye", "le": "left eye",
}
STOP = {"of", "with", "the", "and", "a", "an", "to", "in", "on", "under", "via", "for",
        "k", "c", "o", "kco", "known", "case"}  # "k/c/o" = known case of


QUALIFIERS = {"acute", "chronic", "newly", "diagnosed", "resolved", "mild", "moderate", "severe",
              "uncontrolled", "controlled", "probable", "suspected", "left", "right", "bilateral",
              "primary", "secondary", "recurrent", "known"}


def concept_tokens(s):
    out = []
    for t in norm_text(s).split():
        out += ABBREV.get(t, t).split()
    return {t for t in out if t not in STOP}


def text_match(g, p):
    """Same clinical concept: Jaccard >= 0.5 after abbreviation expansion, or one phrase is a
    reasonably complete subset of the other ("Hypertension" vs "Hypertension, newly diagnosed")."""
    a, b = concept_tokens(g), concept_tokens(p)
    if not a or not b:
        return a == b
    if len(a & b) / len(a | b) >= 0.5:
        return True
    small, large = (a, b) if len(a) <= len(b) else (b, a)
    if not small <= large:
        return False
    # a multi-word phrase inside a longer one counts; a single word only if the rest are qualifiers
    return len(small) >= 2 or (large - small) <= QUALIFIERS


def same_diagnosis(g, p):
    if not isinstance(g, dict) or not isinstance(p, dict):
        return False
    gi, pi = g.get("icd10"), p.get("icd10")
    if gi and pi:
        # match on ICD category (E11 vs E11.9 counts) — description must still roughly agree
        if str(gi).upper().split(".")[0] == str(pi).upper().split(".")[0]:
            return True
    return text_match(g.get("description", ""), p.get("description", ""))


def same_procedure(g, p):
    return text_match(g, p)


def same_line_item(g, p):
    if not isinstance(g, dict) or not isinstance(p, dict):
        return False
    ga, pa = to_number(g.get("amount")), to_number(p.get("amount"))
    if ga is None or pa is None or abs(ga - pa) > 1.0:
        return False
    return jaccard(g.get("description", ""), p.get("description", "")) >= 0.3


LISTS = {
    "diagnoses": same_diagnosis,
    "procedures": same_procedure,
    "line_items": same_line_item,
}


# ---------- scoring ----------

class Tally:
    def __init__(self):
        self.tp = self.fp = self.fn = 0

    def add(self, tp, fp, fn):
        self.tp += tp
        self.fp += fp
        self.fn += fn

    def prf(self):
        p = self.tp / (self.tp + self.fp) if self.tp + self.fp else 1.0
        r = self.tp / (self.tp + self.fn) if self.tp + self.fn else 1.0
        f = 2 * p * r / (p + r) if p + r else 0.0
        return p, r, f


def score_doc(gold, pred):
    """Returns per-field (tp, fp, fn) plus scalar correctness and hallucination counts."""
    out = {}
    scalar_right = scalar_total = halluc = gold_nulls = 0
    for f in SCALARS:
        g, p = get(gold, f), get(pred, f) if pred else None
        ok = scalar_equal(f, g, p)
        scalar_total += 1
        scalar_right += ok
        if is_null(g):
            gold_nulls += 1
            if not is_null(p):
                halluc += 1
                out[f] = (0, 1, 0)
            else:
                out[f] = (0, 0, 0)
        else:
            if ok:
                out[f] = (1, 0, 0)
            elif is_null(p):
                out[f] = (0, 0, 1)
            else:
                out[f] = (0, 1, 1)
    for f, same in LISTS.items():
        out[f] = match_lists(gold.get(f), (pred or {}).get(f), same)
    return out, scalar_right, scalar_total, halluc, gold_nulls


def load_jsonl(path):
    with open(path, encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


NAME_FIELDS = ("patient.name", "hospital.name", "hospital.city")
OCR = str.maketrans({"l": "i", "1": "i", "|": "i", "0": "o", "5": "s"})


def name_tokens(s):
    s = str(s).lower().translate(OCR)
    return [t for t in re.findall(r"[a-z]{3,}|[\u0900-\u097f]{2,}", s) if t not in ("the", "and", "pvt", "ltd")]


def written_in(value, doc):
    """Is a predicted name/city actually written in the document? (OCR-tolerant; catches transliteration/guessing)"""
    toks = name_tokens(value)
    if not toks:
        return True
    d = str(doc).lower().translate(OCR)
    # also see through boxed letters, spaced or pipe-separated (strip pipes before the OCR map turns them into "i")
    dsq = re.sub(r"[\s|]+", "", str(doc).lower()).translate(OCR)
    return sum(t in d or t in dsq for t in toks) / len(toks) >= 0.5


def evaluate(gold_rows, pred_rows):
    preds = {r["id"]: r.get("output") for r in pred_rows}
    overall = Tally()
    per_field = defaultdict(Tally)
    per_group = defaultdict(Tally)
    valid = sr = st = hal = gn = 0
    missing = names = invented = 0
    for row in gold_rows:
        gold = row["gold"]
        if row["id"] not in preds:
            missing += 1
        pred = parse_output(preds.get(row["id"]))
        valid += pred is not None
        if pred is not None and row.get("document"):
            for f in NAME_FIELDS:
                v = get(pred, f)
                if not is_null(v):
                    names += 1
                    invented += not written_in(v, row["document"])
        fields, a, b, c, d = score_doc(gold, pred)
        sr, st, hal, gn = sr + a, st + b, hal + c, gn + d
        for f, (tp, fp, fn) in fields.items():
            overall.add(tp, fp, fn)
            per_field[f].add(tp, fp, fn)
            per_group["lang=" + str(gold.get("language"))].add(tp, fp, fn)
            per_group["type=" + str(gold.get("document_type"))].add(tp, fp, fn)
    n = len(gold_rows)
    p, r, f = overall.prf()
    return {
        "n_docs": n,
        "missing_predictions": missing,
        "json_valid": valid / n if n else 0,
        "micro_precision": p,
        "micro_recall": r,
        "micro_f1": f,
        "scalar_accuracy": sr / st if st else 0,
        "hallucination_rate": hal / gn if gn else 0,
        "invented_name_rate": invented / names if names else 0,
        "per_field_f1": {k: v.prf()[2] for k, v in sorted(per_field.items())},
        "per_group_f1": {k: v.prf()[2] for k, v in sorted(per_group.items())},
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gold", required=True)
    ap.add_argument("--pred", required=True, action="append", help="repeat to compare several models")
    ap.add_argument("--json", help="write full results to this file")
    args = ap.parse_args()

    gold_rows = load_jsonl(args.gold)
    results = {path: evaluate(gold_rows, load_jsonl(path)) for path in args.pred}

    names = list(results)
    w = max(24, *(len(n) for n in names))
    head = ["json_valid", "micro_f1", "micro_precision", "micro_recall", "scalar_accuracy", "hallucination_rate", "invented_name_rate"]
    print(f"{'model':<{w}} " + " ".join(f"{h:>18}" for h in head))
    for name in names:
        r = results[name]
        print(f"{name:<{w}} " + " ".join(f"{r[h]:>18.3f}" for h in head))
        if r["missing_predictions"]:
            print(f"  ! {r['missing_predictions']} gold docs had no prediction (scored as empty)", file=sys.stderr)

    for section in ("per_field_f1", "per_group_f1"):
        print(f"\n{section}")
        keys = sorted({k for r in results.values() for k in r[section]})
        for k in keys:
            print(f"  {k:<28} " + " ".join(f"{results[n][section].get(k, 0):>8.3f}" for n in names))

    if args.json:
        with open(args.json, "w", encoding="utf-8") as fh:
            json.dump(results, fh, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()
