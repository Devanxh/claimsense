#!/usr/bin/env python3
"""Assemble the public release: release/model (LoRA adapter + inference files) and release/dataset.

  python3 scripts/build_release.py            # needs models/run6 and data/raw/*

release/model/    adapter (run 7), adapter_config.json pointing at Qwen/Qwen3.5-4B, system_prompt.txt,
                  normalize_ocr.py, example.py, README.md (model card, from docs/MODEL_CARD.md)
release/dataset/  train.jsonl   the 6,890 rows run 7 was trained on, with their source (contact emails/phones masked)
                  test_original / test_hard / test_holdout / test_marathi .jsonl   hand-written test sets
                  README.md (dataset card, from docs/DATASET_CARD.md)
"""
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import build_sft as b  # noqa: E402
from evaluate import parse_output  # noqa: E402

# Training sources in the order all_v7 was built (see models/RUNS.txt)
SOURCES = [
    ("pilot.jsonl", "adaption_invent"), ("pilot_hi.jsonl", "adaption_invent"), ("pilot_hinglish.jsonl", "adaption_invent"),
    ("en_2500.jsonl", "adaption_invent"), ("hi_1250.jsonl", "adaption_invent"), ("hinglish_1500.jsonl", "adaption_invent"),
    ("hi_hard_750.jsonl", "adaption_invent_targeted"), ("hard_500.jsonl", "adaption_invent_targeted"),
    ("forms_700.jsonl", "template_irdai_forms"), ("mr_merged.jsonl", "adaption_localize_marathi"),
]


EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}")
PHONE = re.compile(r"(?<![0-9])(?:\+91[- ]?)?[6-9][0-9]{4}[- ]?[0-9]{5}(?![0-9])")


def mask_contacts(doc, label):
    """Generated documents invent contact emails and mobile numbers that could belong to real people: mask them.
    Values used in the label (e.g. a 10-digit policy number) are left alone."""
    keep = json.dumps(label, ensure_ascii=False)
    doc = EMAIL.sub(lambda m: m.group(0) if m.group(0) in keep else "contact@example.com", doc)
    return PHONE.sub(lambda m: m.group(0) if re.sub(r"\D", "", m.group(0))[-10:] in keep else "98XXXXXX00", doc)


def build_train():
    test_names = [((json.loads(l).get("gold") or {}).get("patient") or {}).get("name")
                  for l in open(ROOT / "data/test/gold.jsonl", encoding="utf-8")]
    test_names = [n for n in test_names if n]
    later = []  # names from the later test sets: any row mentioning them was removed too (as for all_v8)
    for f in ("gold_hard.jsonl", "gold_holdout.jsonl", "gold_marathi.jsonl"):
        for l in open(ROOT / "data/test" / f, encoding="utf-8"):
            g = json.loads(l)["gold"]
            later += [n for n in (g["patient"]["name"], g["hospital"]["name"]) if n]
    rows = []
    for fname, source in SOURCES:
        for row in b.read_rows(ROOT / "data/raw" / fname):
            doc = b.pick(row, "enhanced_prompt", "prompt", "document")
            comp = b.pick(row, "enhanced_completion", "completion", "gold")
            obj = parse_output(comp) if comp is not None else None
            if not doc or obj is None:
                continue
            obj = b.clean(obj, doc)
            if b.problems(obj, doc) or any(n in doc for n in test_names):
                continue
            if any(n in doc for n in later):
                continue
            rows.append({"source": source, "language": obj["language"], "document_type": obj["document_type"],
                         "document": mask_contacts(doc.strip(), obj), "label": obj})
    for i, r in enumerate(rows):
        r["id"] = f"train-{i:05d}"
    return rows


def main():
    out = ROOT / "release"
    shutil.rmtree(out, ignore_errors=True)

    # ---------- model ----------
    m = out / "model"
    m.mkdir(parents=True)
    src = ROOT / "models/run7"
    shutil.copy(src / "adapter_model.safetensors", m)
    cfg = json.loads((src / "adapter_config.json").read_text())
    cfg["base_model_name_or_path"] = "Qwen/Qwen3.5-4B"
    (m / "adapter_config.json").write_text(json.dumps(cfg, indent=2))
    shutil.copy(src / "system_prompt.txt", m)  # the prompt this adapter was trained with
    shutil.copy(ROOT / "scripts/normalize_ocr.py", m)
    shutil.copy(ROOT / "release_files/example.py", m)
    shutil.copy(ROOT / "docs/MODEL_CARD.md", m / "README.md")
    shutil.copy(ROOT / "LICENSE", m)

    # ---------- dataset ----------
    d = out / "dataset"
    d.mkdir(parents=True)
    train = build_train()
    with open(d / "train.jsonl", "w", encoding="utf-8") as fh:
        for r in train:
            fh.write(json.dumps({k: r[k] for k in ("id", "source", "language", "document_type", "document", "label")},
                                ensure_ascii=False) + "\n")
    for name, fname in (("test_original", "gold.jsonl"), ("test_hard", "gold_hard.jsonl"), ("test_holdout", "gold_holdout.jsonl"),
                         ("test_marathi", "gold_marathi.jsonl")):
        with open(d / f"{name}.jsonl", "w", encoding="utf-8") as fh:
            for l in open(ROOT / "data/test" / fname, encoding="utf-8"):
                r = json.loads(l)
                fh.write(json.dumps({"id": r["id"], "language": r["gold"]["language"], "document_type": r["gold"]["document_type"],
                                     "document": r["document"], "label": r["gold"]}, ensure_ascii=False) + "\n")
    shutil.copy(ROOT / "docs/DATASET_CARD.md", d / "README.md")

    from collections import Counter
    print(f"model:   {sorted(p.name for p in m.iterdir())}")
    print(f"dataset: train {len(train)} rows {dict(Counter(r['source'] for r in train))}")
    print(f"         languages {dict(Counter(r['language'] for r in train))}")


if __name__ == "__main__":
    main()
