#!/usr/bin/env python3
"""Turn Adaption Localize output into training rows with labels we trust.

Localize translates both the document and its JSON label. The translated document is what we want; the
translated label is not: it translates diagnoses (we keep them in English), writes gender as "महिला" and dates as
dd/mm/yyyy. So the label is rebuilt from the verified source row (joined by translation_join_id):

  from the source label (verified, language-independent): document_type, age, gender, IDs, dates, diagnoses,
      procedures, line-item categories/quantities/amounts, totals
  from the localized label ("as written" fields): patient name, hospital name and city, line-item descriptions

The result then goes through build_sft.py like any generated row, so rows where translation changed a number or
dropped a name fail grounding and are removed. Rows whose text isn't detected as Marathi are dropped too.

  python3 scripts/merge_localized.py data/raw/mr_pilot.jsonl --out data/raw/mr_merged.jsonl
"""
import argparse
import copy
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_sft import is_marathi  # noqa: E402
from evaluate import parse_output  # noqa: E402


def merge(src_label, loc_label):
    out = copy.deepcopy(src_label)
    for part, key in (("patient", "name"), ("hospital", "name"), ("hospital", "city")):
        s = (src_label.get(part) or {}).get(key)
        loc = (loc_label.get(part) or {}).get(key)
        if s and not loc:
            return None, f"lost {part}.{key}"
        out.setdefault(part, {})[key] = loc if s else None
    s_items, l_items = src_label.get("line_items") or [], loc_label.get("line_items") or []
    if len(s_items) != len(l_items):
        return None, "line item count changed"
    for item, loc in zip(out.get("line_items") or [], l_items):
        if not loc.get("description"):
            return None, "lost line item description"
        item["description"] = loc["description"]
    out["language"] = "mr"
    return out, None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inputs", nargs="+")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    rows = [json.loads(l) for f in a.inputs for l in open(f, encoding="utf-8")]
    src = {r["translation_join_id"]: r for r in rows if r.get("target_language") == "original"}
    why, kept = Counter(), []
    for r in rows:
        if r.get("target_language") == "original":
            continue
        doc = r.get("enhanced_prompt") or r.get("original_prompt")
        s = src.get(r.get("translation_join_id"))
        sl = parse_output((s or {}).get("original_completion"))
        ll = parse_output(r.get("enhanced_completion") or r.get("original_completion"))
        if not (doc and sl and ll):
            why["missing source or label"] += 1
            continue
        if not is_marathi(doc):
            why["not detected as Marathi"] += 1
            continue
        label, err = merge(sl, ll)
        if err:
            why[err] += 1
            continue
        kept.append({"prompt": doc.strip(), "completion": json.dumps(label, ensure_ascii=False)})
    with open(a.out, "w", encoding="utf-8") as fh:
        for k in kept:
            fh.write(json.dumps(k, ensure_ascii=False) + "\n")
    print(f"merged {len(kept)} of {len(kept) + sum(why.values())} localized rows -> {a.out}; dropped: {dict(why)}")


if __name__ == "__main__":
    main()
