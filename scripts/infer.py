#!/usr/bin/env python3
"""Run a model over the test set and write predictions for evaluate.py.

Meant for a GPU box (a free Kaggle T4/P100 notebook works for 3-4B models):
  pip install -q transformers peft accelerate
  python3 scripts/infer.py --gold data/test/gold.jsonl --base Qwen/Qwen3.5-4B --out results/base.jsonl
  python3 scripts/infer.py --gold data/test/gold.jsonl --base Qwen/Qwen3.5-4B \
      --adapter models/adapter --out results/tuned.jsonl

For an API baseline (e.g. a frontier model) write {"id", "output"} rows yourself in the same format.
"""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gold", required=True)
    ap.add_argument("--base", required=True)
    ap.add_argument("--adapter", help="LoRA adapter dir from the AutoScientist download")
    ap.add_argument("--out", required=True)
    ap.add_argument("--max-new-tokens", type=int, default=1536)
    args = ap.parse_args()

    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    tok = AutoTokenizer.from_pretrained(args.adapter or args.base)
    model = AutoModelForCausalLM.from_pretrained(args.base, torch_dtype=torch.bfloat16, device_map="auto")
    if args.adapter:
        from peft import PeftModel
        model = PeftModel.from_pretrained(model, args.adapter)
    model.eval()

    system = (ROOT / "prompts" / "system_prompt.txt").read_text(encoding="utf-8")
    rows = [json.loads(l) for l in open(args.gold, encoding="utf-8") if l.strip()]
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)

    with open(args.out, "w", encoding="utf-8") as fh:
        for i, row in enumerate(rows, 1):
            # Must match the prompt format used in training (see build_sft.py)
            msgs = [{"role": "user", "content": system + "\n\nDocument:\n" + row["document"]}]
            ids = tok.apply_chat_template(msgs, add_generation_prompt=True, return_tensors="pt").to(model.device)
            with torch.no_grad():
                gen = model.generate(ids, max_new_tokens=args.max_new_tokens, do_sample=False)
            text = tok.decode(gen[0, ids.shape[1]:], skip_special_tokens=True)
            fh.write(json.dumps({"id": row["id"], "output": text}, ensure_ascii=False) + "\n")
            print(f"[{i}/{len(rows)}] {row['id']}", flush=True)


if __name__ == "__main__":
    main()
