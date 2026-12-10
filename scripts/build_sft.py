#!/usr/bin/env python3
"""Turn invented/adapted rows into the training CSV and validate every completion.

Input : JSONL/CSV exported from Adaptive Data (columns enhanced_prompt/enhanced_completion,
        or prompt/completion).
Output: data/train/train.csv with columns prompt,completion — prompt already includes the
        system instructions so training and inference (infer.py) see the same text.

  python3 scripts/build_sft.py data/raw/invented.jsonl --out data/train/train.csv
Rows whose completion is not valid JSON, breaks the schema, or has amounts that don't add
up are dropped and counted, so you can see how clean the generated data is.
"""
import argparse
import csv
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from evaluate import parse_output, to_number  # noqa: E402
from normalize_ocr import normalize  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = json.loads((ROOT / "schema" / "claim_schema.json").read_text(encoding="utf-8"))
REQUIRED = SCHEMA["required"]


def read_rows(path):
    p = Path(path)
    if p.suffix == ".csv":
        with open(p, encoding="utf-8", newline="") as fh:
            return list(csv.DictReader(fh))
    return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]


def pick(row, *names):
    for n in names:
        if row.get(n):
            return row[n]
    return None


ENUMS = {
    "document_type": SCHEMA["properties"]["document_type"]["enum"],
    "language": SCHEMA["properties"]["language"]["enum"],
}
CATEGORIES = SCHEMA["properties"]["line_items"]["items"]["properties"]["category"]["enum"]
DEVANAGARI_DIGITS = str.maketrans("०१२३४५६७८९", "0123456789")


def devanagari_share(doc):
    letters = re.findall(r"[A-Za-z\u0900-\u097F]", doc)
    return sum("\u0900" <= c <= "\u097F" for c in letters) / max(1, len(letters))


# Marathi and Hindi share the Devanagari script: tell them apart by whole words only one of them uses
MR_WORDS = set("आहे आहेत आणि नाही मध्ये साठी पासून झाले झाली झाला केली केले केला दवाखाना रुग्णालय रुग्णाचे रुग्णाची रुग्णाचा वय नाव पत्ता एकूण सवलत दिवस औषधे तपासणी मुलगा मुलगी वडील आई पती सौ सौ. यांचे यांची येथे होते होती करण्यात दाखल निदान: शस्त्रक्रिया रक्कम देय बिल क्रमांक".split())
HI_WORDS = set("है हैं के की का में और नहीं लिए से को था थी नाम उम्र आयु पता कुल मरीज रोगी अस्पताल दवाई दवा जांच जाँच छूट दिन बेटा बेटी पति गया गई किया दिया".split())
# words shared by both languages (निदान, बिल, क्रमांक, रक्कम...) must not decide: keep only the distinctive ones
MR_WORDS -= {"निदान:", "बिल", "क्रमांक", "रक्कम", "देय", "शस्त्रक्रिया", "रुग्णालय", "दाखल"}
TOK = re.compile(r"[ऀ-ॿ]+\.?")
def marathi_votes(doc):
    toks = TOK.findall(doc)
    return sum(t in MR_WORDS or t.endswith("च्या") for t in toks), sum(t in HI_WORDS for t in toks)
def is_marathi(doc):
    mr, hi = marathi_votes(doc)
    return mr >= 2 and mr > hi


def language_from_doc(doc, labelled):
    """The generator's hi/mixed labels don't track the text, so derive them from the script mix."""
    share = devanagari_share(doc)
    if share >= 0.5:
        return "mr" if is_marathi(doc) else "hi"
    if share >= 0.1:
        return "mixed"
    return labelled if labelled in ("en", "hinglish") else "en"


TITLE = re.compile(r"^(श्रीमती|श्रीमान|श्री|सुश्री|कुमारी|सौ\.?|चि\.|कु\.|डॉ\.?|स्व\.|Smt|Shri|Sri|Mrs|Mr|Ms|Miss|Dr|Kum|Late|Baby(?!\s+of\b)|Master|Sh)\.?\s+", re.I)
GENDER_CUE = re.compile(
    r"(?i)\b(male|female|sex|gender|purush|mahila|ladka|ladki|beta|beti|son|daughter|wife|husband|w/o|s/o|d/o|"
    r"mrs|mr|ms|smt|shri|sri|kum|miss|master|baby|he|she|his|her)\b|\d+\s*(y|yrs?|years?|saal|sal|varsh|वर्ष|साल)?[\s/,|-]+[mf]\b|"
    r"\b[mf]\s*/\s*\d+|पुरुष|महिला|स्त्री|लिंग|पुत्र|पुत्री|पत्नी|पति|पती|श्रीमती|श्री|कुमारी|सुश्री|बेटा|बेटी|मुलगा|मुलगी|सौ\.|चि\.")


def strip_title(name):
    prev = None
    while prev != name:
        prev, name = name, TITLE.sub("", name).strip()
    return name or prev


DISCOUNT_CUE = re.compile(r"(?i)disc|concession|rebate|less|waiv|छूट|रियायत|डिस्काउंट|सवलत|सूट")
QTY_CUE = re.compile(r"(?i)qty|quantity|\bnos?\b|units?|\bx\s*\d|\d\s*x\b|days?|tabs?|strips?|मात्रा|संख्या|दिन|नग|गोली|दिवस|गोळ्या")


def clean(obj, doc=""):
    """Fix harmless formatting drift in generated labels instead of dropping the row."""
    # Never invent: a discount of 0 or a quantity of 1 the document doesn't show is null
    if doc and obj.get("discount") in (0, 0.0, "0") and not DISCOUNT_CUE.search(doc):
        obj["discount"] = None
    if doc and not QTY_CUE.search(doc):
        for i in obj.get("line_items") or []:
            if isinstance(i, dict) and i.get("quantity") in (1, 1.0, "1"):
                i["quantity"] = None
    p = obj.get("patient")
    # Convention: names without titles (Smt./Mr./श्रीमती ...); gender only if the document states or implies it
    if isinstance(p, dict) and isinstance(p.get("name"), str):
        p["name"] = strip_title(p["name"].strip())
    if isinstance(p, dict) and p.get("gender") and doc and not GENDER_CUE.search(doc):
        p["gender"] = None
    if isinstance(p, dict) and isinstance(p.get("gender"), str):
        g = p["gender"].strip().lower()
        p["gender"] = {"m": "male", "f": "female"}.get(g, g)
    for k in ("document_type", "language"):
        if isinstance(obj.get(k), str):
            obj[k] = obj[k].strip().lower()
    if doc:
        obj["language"] = language_from_doc(doc, obj.get("language"))
    # Convention: currency is always INR (every document here is Indian)
    obj["currency"] = "INR"
    # Convention: on bills with no discount, net payable = total. Claim forms / estimates have no
    # "payable" amount, so net stays null there unless a different net amount is printed.
    total, disc, net = obj.get("total_amount"), obj.get("discount"), obj.get("net_payable")
    if obj.get("document_type") == "claim_form":
        if net is not None and total is not None and not disc and abs(net - total) < 1:
            obj["net_payable"] = None
    elif net is None and total is not None and not disc:
        obj["net_payable"] = total
    for i in obj.get("line_items") or []:
        if isinstance(i, dict):
            if isinstance(i.get("category"), str):
                i["category"] = i["category"].strip().lower()
            if i.get("amount") is not None:
                i["amount"] = to_number(i["amount"])
    for k in ("total_amount", "discount", "net_payable"):
        if obj.get(k) is not None:
            obj[k] = to_number(obj[k])
    return obj


def doc_numbers(doc):
    """Every number written in the document, commas removed (12,450.00 -> 12450.0)."""
    # also read boxed digits ("1 8 4 5 0 0") the way the OCR pre-processor joins them
    text = (doc + "\n" + normalize(doc)).translate(DEVANAGARI_DIGITS)
    nums = set()
    for m in re.findall(r"\d[\d,]*(?:\.\d+)?", text):
        try:
            nums.add(float(m.replace(",", "")))
        except ValueError:
            pass
    return nums


def squash(s):
    return re.sub(r"[^0-9a-z]", "", str(s).lower())


def ungrounded(obj, doc):
    """Values in the label that the document never states: the model would learn to invent them."""
    errs = []
    nums = doc_numbers(doc)
    amounts = [("total_amount", obj.get("total_amount")), ("discount", obj.get("discount")),
               ("net_payable", obj.get("net_payable"))]
    amounts += [("line_item", i.get("amount")) for i in obj.get("line_items") or [] if isinstance(i, dict)]
    for name, v in amounts:
        if v is not None and v != 0 and float(v) not in nums:
            errs.append(f"ungrounded {name} {v}")
    flat = squash(doc.translate(DEVANAGARI_DIGITS))
    for k in ("policy_number", "claim_number"):
        v = obj.get(k)
        if v and squash(v) not in flat:
            errs.append(f"ungrounded {k} {v}")
    return errs


META = re.compile(r"(दस्तावेज़ शुरू|सहयोगियों|यह एक \S+ (बिल|सारांश|फॉर्म|रिपोर्ट)|this is an? |document (starts|begins)|here is|below is)", re.I)
HINGLISH_WORDS = re.compile(r"\b(hai|hain|ka|ki|ke|ko|se|mein|nahi|din|dawai|mareez|bukhar|aur|kiya|gaya|diya|karein|lena|liye|bhi|sirf|abhi|dard|ilaj)\b", re.I)


NAME_STOP = {"the", "and", "pvt", "ltd", "dr", "smt", "shri", "mrs", "sri"}


def name_grounded(val, doc):
    """A Latin-script name/city must be written in the document (not transliterated from Devanagari or inferred)."""
    if not isinstance(val, str) or not re.search(r"[A-Za-z]", val) or re.search("[\u0900-\u097f]", val):
        return True
    toks = [t for t in re.findall(r"[a-z]+", val.lower()) if len(t) >= 3 and t not in NAME_STOP]
    d, sq = doc.lower(), squash(doc)
    return not toks or sum(t in d or t in sq for t in toks) / len(toks) >= 0.5


def problems(obj, doc):
    for k, v in (("patient.name", (obj.get("patient") or {}).get("name")),
                 ("hospital.name", (obj.get("hospital") or {}).get("name")),
                 ("hospital.city", (obj.get("hospital") or {}).get("city"))):
        if not name_grounded(v, doc):
            return [f"transliterated/inferred {k}"]
    if re.search(r"\((fake|dummy|sample)\)", doc + json.dumps(obj), re.I):
        return ["placeholder/celebrity name"]
    errs = []
    if META.search(doc[:300]):
        errs.append("meta preamble")
    if obj.get("language") == "hinglish" and len(HINGLISH_WORDS.findall(doc)) < 3:
        errs.append("not hinglish")
    missing = [k for k in REQUIRED if k not in obj]
    if missing:
        errs.append("missing keys " + ",".join(missing))
    extra = [k for k in obj if k not in SCHEMA["properties"]]
    if extra:
        errs.append("extra keys " + ",".join(extra))
    for k, allowed in ENUMS.items():
        if obj.get(k) not in allowed:
            errs.append(f"bad {k} {obj.get(k)}")
    p = obj.get("patient") or {}
    if p.get("gender") not in ("male", "female", "other", None):
        errs.append(f"bad gender {p.get('gender')}")
    items = obj.get("line_items") or []
    if any(not isinstance(i, dict) or i.get("category") not in CATEGORIES for i in items):
        errs.append("bad category")
    errs += ungrounded(obj, doc)
    total, disc, net = to_number(obj.get("total_amount")), to_number(obj.get("discount")), to_number(obj.get("net_payable"))
    priced = [i for i in items if isinstance(i, dict) and i.get("amount") is not None]
    if priced and len(priced) == len(items) and total is not None:
        s = sum(to_number(i.get("amount")) or 0 for i in priced)
        if abs(s - total) > max(2.0, 0.01 * total):
            errs.append(f"line items sum {s} != total {total}")
    if total is not None and disc is not None and net is not None and abs(total - disc - net) > 2:
        errs.append("net_payable != total - discount")
    return errs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inputs", nargs="+")
    ap.add_argument("--test", help="gold.jsonl: drop rows that mention a test-set patient name")
    ap.add_argument("--out", default=str(ROOT / "data" / "train" / "train.csv"))
    args = ap.parse_args()

    system = (ROOT / "prompts" / "system_prompt.txt").read_text(encoding="utf-8")
    kept, dropped = [], {}
    test_names = []
    if args.test:
        for line in open(args.test, encoding="utf-8"):
            name = ((json.loads(line).get("gold") or {}).get("patient") or {}).get("name")
            if name:
                test_names.append(name)
    for path in args.inputs:
        for row in read_rows(path):
            doc = pick(row, "enhanced_prompt", "prompt", "document")
            comp = pick(row, "enhanced_completion", "completion", "gold")
            obj = parse_output(comp) if comp is not None else None
            if not doc or obj is None:
                dropped["unparseable"] = dropped.get("unparseable", 0) + 1
                continue
            obj = clean(obj, doc)
            errs = problems(obj, doc)
            if not errs and any(n in doc for n in test_names):
                errs = ["test-set name"]
            if errs:
                key = " ".join(errs[0].split(" ")[:2])
                dropped[key] = dropped.get(key, 0) + 1
                continue
            kept.append({
                "prompt": system + "\n\nDocument:\n" + doc.strip(),
                "completion": json.dumps(obj, ensure_ascii=False),
            })

    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    with open(args.out, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["prompt", "completion"], lineterminator="\n")  # uniform LF: Adaption rejects mixed endings
        w.writeheader()
        w.writerows(kept)
    print(f"kept {len(kept)} rows -> {args.out}")
    for k, v in sorted(dropped.items(), key=lambda kv: -kv[1]):
        print(f"  dropped {v:>5}  {k}")
    if len(kept) < 1000:
        print("  ! AutoScientist needs >= 1,000 rows for most models (20,000 recommended)")


if __name__ == "__main__":
    main()
