import json, sys

cells = []
def md(s): cells.append({"cell_type": "markdown", "metadata": {}, "source": s.strip("\n")})
def code(s): cells.append({"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": s.strip("\n")})

md("""
# ClaimSense benchmark: base Qwen3.5-4B vs fine-tuned adapters

Scores the base model and each ClaimSense LoRA adapter on the hand-labelled held-out test set
(Indian hospital bills, discharge summaries, claim forms, pharmacy bills and lab reports in English, Hindi and Hinglish).

**Setup:** attach the `claimsense-bench` dataset (test set, scoring script, prompt, adapters), set *Accelerator → GPU T4 x2*, turn *Internet* on, then *Run All*.

Metrics come from `evaluate.py`: field-level micro F1 over every stated fact, scalar accuracy, JSON validity and
**hallucination rate** (fields filled in that the document never states).
""")

code("""
!pip install -q -U "transformers>=4.57" peft accelerate
""")

code("""
import glob, json, os, re, sys, time
os.environ.setdefault('PYTORCH_CUDA_ALLOC_CONF', 'expandable_segments:True')
from pathlib import Path
import torch

# Find the attached dataset (whatever Kaggle named the folder)
BUNDLE = Path(next(p for p in glob.glob('/kaggle/input/**/gold.jsonl', recursive=True))).parent
print('bundle:', BUNDLE)
sys.path.insert(0, str(BUNDLE))
import claimsense_eval as ev   # scripts/evaluate.py, renamed to avoid clashing with HF `evaluate`

BASE_MODEL = 'Qwen/Qwen3.5-4B'
OUT = Path('/kaggle/working'); OUT.mkdir(exist_ok=True)
# Adapters may arrive unpacked or as adapters.zip depending on how Kaggle stored the upload
cfgs = glob.glob('/kaggle/input/**/adapter_config.json', recursive=True)
if not cfgs:
    import zipfile
    for z in glob.glob('/kaggle/input/**/adapters.zip', recursive=True):
        zipfile.ZipFile(z).extractall(OUT / 'adapters')
    cfgs = glob.glob(str(OUT / 'adapters' / '**' / 'adapter_config.json'), recursive=True)
ADAPTERS = {Path(c).parent.name: str(Path(c).parent) for c in sorted(cfgs)}

BATCH_SIZE = 6            # at most this many docs per batch...
TOKEN_BUDGET = 16000     # ...and at most this many (prompt + new) tokens per batch, so long documents don't run out of GPU memory
MAX_NEW_TOKENS = 1536
if torch.cuda.is_available() and torch.cuda.is_bf16_supported():
    DTYPE = torch.bfloat16
else:
    DTYPE = torch.float16          # T4 / P100. If outputs are garbage, set torch.float32 (fits on 2x T4)

gold = [json.loads(l) for l in open(BUNDLE / 'gold.jsonl', encoding='utf-8')]
SYSTEM = (BUNDLE / 'system_prompt.txt').read_text(encoding='utf-8')
# Optional OCR pre-processing (scripts/normalize_ocr.py): joins boxed block letters before the model sees the text
NORMALIZE = (BUNDLE / 'normalize_ocr.py').exists()
if NORMALIZE:
    from normalize_ocr import normalize
print(len(gold), 'test docs | adapters:', list(ADAPTERS), '| dtype:', DTYPE, '| GPUs:', torch.cuda.device_count(), '| normalize:', NORMALIZE)
""")

md("""
## Load the base model once
The adapters were trained on Qwen3.5's full (vision-capable) model class, so the base is loaded with that class for the LoRA weights to attach.
""")

code("""
from transformers import AutoTokenizer
try:
    from transformers import AutoModelForImageTextToText as ModelClass
except ImportError:
    from transformers import AutoModelForVision2Seq as ModelClass

tok = AutoTokenizer.from_pretrained(BASE_MODEL)
tok.padding_side = 'left'
if tok.pad_token is None:
    tok.pad_token = tok.eos_token

model = ModelClass.from_pretrained(BASE_MODEL, torch_dtype=DTYPE, device_map='auto')
model.eval()
print(type(model).__name__, f'{sum(p.numel() for p in model.parameters())/1e9:.2f}B params')
""")

code("""
THINK = re.compile(r'<think>.*?</think>', re.S)

def build_prompt(doc, system):
    if NORMALIZE:
        doc = normalize(doc)
    # Same text as training: system instructions + document in one user turn
    msgs = [{'role': 'user', 'content': system + '\\n\\nDocument:\\n' + doc}]
    return tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True, enable_thinking=False)

@torch.no_grad()
def predict(m, label, system=None):
    system = system or SYSTEM
    rows, t0 = [], time.time()
    # Length-aware batching: sort by prompt length, fill each batch up to the token budget
    order = sorted(gold, key=lambda r: len(tok(build_prompt(r['document'], system))['input_ids']))
    batches, cur = [], []
    for r in order:
        n = len(tok(build_prompt(r['document'], system))['input_ids'])
        if cur and (len(cur) >= BATCH_SIZE or (len(cur) + 1) * (n + MAX_NEW_TOKENS) > TOKEN_BUDGET):
            batches.append(cur); cur = []
        cur.append(r)
    if cur:
        batches.append(cur)
    for batch in batches:
        enc = tok([build_prompt(r['document'], system) for r in batch], return_tensors='pt', padding=True).to(m.device)
        out = m.generate(**enc, max_new_tokens=MAX_NEW_TOKENS, do_sample=False, pad_token_id=tok.pad_token_id)
        for r, seq in zip(batch, out[:, enc['input_ids'].shape[1]:]):
            text = THINK.sub('', tok.decode(seq, skip_special_tokens=True)).strip()
            rows.append({'id': r['id'], 'output': text})
        print(f'  {label}: {len(rows)}/{len(gold)}  ({time.time()-t0:.0f}s)', flush=True)
    path = OUT / f'pred_{label}.jsonl'
    path.write_text(''.join(json.dumps(x, ensure_ascii=False) + '\\n' for x in rows), encoding='utf-8')
    return path
""")

md("## Run every model")

code("""
from peft import PeftModel

pred_files = {'base': predict(model, 'base')}

peft_model = None
for name, path in ADAPTERS.items():
    if peft_model is None:
        peft_model = PeftModel.from_pretrained(model, path, adapter_name=name)
    else:
        peft_model.load_adapter(path, adapter_name=name)
    peft_model.set_adapter(name)
    peft_model.eval()
    # Each adapter is tested with the instructions it was trained on, if it ships them
    sp = Path(path) / 'system_prompt.txt'
    system = sp.read_text(encoding='utf-8') if sp.exists() else SYSTEM
    print(name, 'prompt:', 'own' if sp.exists() else 'current')
    pred_files[name] = predict(peft_model, name, system)
""")

md("## Results")

code("""
results = {name: ev.evaluate(gold, ev.load_jsonl(p)) for name, p in pred_files.items()}
(OUT / 'results.json').write_text(json.dumps(results, indent=2, ensure_ascii=False))

cols = ['json_valid', 'micro_f1', 'micro_precision', 'micro_recall', 'scalar_accuracy', 'hallucination_rate']
print(f"{'model':<10}" + ''.join(f'{c:>20}' for c in cols))
for name, r in results.items():
    print(f'{name:<10}' + ''.join(f'{r[c]:>20.3f}' for c in cols))

for section in ('per_group_f1', 'per_field_f1'):
    print('\\n' + section)
    for k in sorted({k for r in results.values() for k in r[section]}):
        print(f'  {k:<26}' + ''.join(f'{results[n][section].get(k, 0):>10.3f}' for n in results))
""")

md("## Markdown table for the model card")

code("""
print('| Model | JSON valid | Micro F1 | Scalar acc. | Hallucination ↓ |')
print('|---|---|---|---|---|')
for name, r in results.items():
    print(f"| {name} | {r['json_valid']:.1%} | {r['micro_f1']:.3f} | {r['scalar_accuracy']:.1%} | {r['hallucination_rate']:.1%} |")
""")

md("## Where the best model still goes wrong")

code("""
best = max(results, key=lambda n: results[n]['micro_f1'])
preds = {r['id']: r['output'] for r in ev.load_jsonl(pred_files[best])}
print('best:', best)
for g in gold:
    p = ev.parse_output(preds.get(g['id']))
    if p is None:
        print(f"\\n{g['id']}: unparseable output -> {preds.get(g['id'], '')[:200]!r}")
        continue
    wrong = [f for f in ev.SCALARS if not ev.scalar_equal(f, ev.get(g['gold'], f), ev.get(p, f))]
    if wrong:
        print(f"\\n{g['id']} ({g['gold']['language']}/{g['gold']['document_type']})")
        for f in wrong:
            print(f'   {f:<16} gold={ev.get(g["gold"], f)!r:<40} pred={ev.get(p, f)!r}')
""")

nb = {"cells": cells, "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
      "language_info": {"name": "python"}}, "nbformat": 4, "nbformat_minor": 5}
json.dump(nb, open(sys.argv[1], "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("wrote", sys.argv[1])
