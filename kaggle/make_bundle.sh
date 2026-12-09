#!/usr/bin/env bash
# Builds dist/claimsense-bench/ (+ .zip) to upload as a Kaggle Dataset for the benchmark notebook.
# Usage: [GOLD=data/test/gold_hard.jsonl] [NORMALIZE=1] kaggle/make_bundle.sh run1 run2 ...   (folders under models/)
set -euo pipefail
cd "$(dirname "$0")/.."
OUT=dist/claimsense-bench
rm -rf "$OUT" && mkdir -p "$OUT/adapters"
cp scripts/evaluate.py "$OUT/claimsense_eval.py"
[ "${NORMALIZE:-0}" = 1 ] && cp scripts/normalize_ocr.py "$OUT/"   # NORMALIZE=1: apply the OCR pre-processor
cp prompts/system_prompt.txt "$OUT/"
cp "${GOLD:-data/test/gold.jsonl}" "$OUT/gold.jsonl"   # the notebook always reads gold.jsonl
for run in "$@"; do
  src=models/$run; dst=$OUT/adapters/$run
  [ -f "$src/adapter_config.json" ] || { echo "missing $src/adapter_config.json" >&2; exit 1; }
  mkdir -p "$dst"
  cp "$src"/adapter_model.safetensors "$dst/"
  [ -f "$src/system_prompt.txt" ] && cp "$src/system_prompt.txt" "$dst/"  # prompt the adapter was trained with
  # Point the adapter at the public base model instead of the training provider's copy
  python3 - "$src/adapter_config.json" "$dst/adapter_config.json" <<'PY'
import json, sys
c = json.load(open(sys.argv[1])); c["base_model_name_or_path"] = "Qwen/Qwen3.5-4B"
json.dump(c, open(sys.argv[2], "w"), indent=2)
PY
done
cat > "$OUT/dataset-metadata.json" <<'JSON'
{"title": "ClaimSense benchmark bundle", "id": "devanxhh/claimsense-bench-v8", "licenses": [{"name": "CC-BY-4.0"}]}
JSON
(cd dist && rm -f claimsense-bench.zip && zip -qr claimsense-bench.zip claimsense-bench)
du -sh "$OUT" dist/claimsense-bench.zip
find "$OUT" -type f | sort
