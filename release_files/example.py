"""ClaimSense: extract structured JSON from OCR text of an Indian medical / health-insurance document.

  pip install "transformers>=4.57" peft accelerate torch
  python example.py            # runs on a GPU with ~10 GB free (bf16); CPU works but is slow

Files next to this script (all in the model repo): system_prompt.txt, normalize_ocr.py
"""
import json
import re
from pathlib import Path

import torch
from peft import PeftModel
from transformers import AutoModelForImageTextToText, AutoTokenizer

from normalize_ocr import normalize  # joins boxed block letters: "K U L K A R N I" -> "KULKARNI"

BASE = "Qwen/Qwen3.5-4B"
ADAPTER = "devanxh/ClaimSense-Qwen3.5-4B"  # or the local folder containing adapter_model.safetensors
HERE = Path(__file__).resolve().parent
SYSTEM = (HERE / "system_prompt.txt").read_text(encoding="utf-8")

tok = AutoTokenizer.from_pretrained(BASE)
dtype = torch.bfloat16 if torch.cuda.is_available() and torch.cuda.is_bf16_supported() else torch.float32
# The adapter was trained on Qwen3.5's full model class, so load the base with the same class
model = AutoModelForImageTextToText.from_pretrained(BASE, torch_dtype=dtype, device_map="auto")
model = PeftModel.from_pretrained(model, ADAPTER).eval()


def extract(document: str) -> dict:
    """OCR text in, dict out (keys: document_type, language, patient, hospital, policy_number, claim_number,
    admission_date, discharge_date, diagnoses, procedures, line_items, total_amount, discount, net_payable, currency)."""
    msgs = [{"role": "user", "content": SYSTEM + "\n\nDocument:\n" + normalize(document)}]
    prompt = tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True, enable_thinking=False)
    enc = tok(prompt, return_tensors="pt").to(model.device)
    with torch.no_grad():
        out = model.generate(**enc, max_new_tokens=1536, do_sample=False)
    text = tok.decode(out[0, enc["input_ids"].shape[1]:], skip_special_tokens=True)
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S)
    return json.loads(text[text.find("{"): text.rfind("}") + 1])


if __name__ == "__main__":
    doc = """
GANGA SEVA NURSING HOME, Bhagalpur
Bill No: GSN/2214      Date: 18/11/2026
Patient: Mrs. Sunita Devi     Age: 45 Y / F
DOA: 14/11/2026   DOD: 18/11/2026
Diagnosis: Dengue fever with thrombocytopenia
Room charges (4 days x 1,500) ........ 6,000
Medicines ............................ 4,350
Lab investigations ................... 2,800
Total ................................ 13,150
"""
    print(json.dumps(extract(doc), indent=2, ensure_ascii=False))
