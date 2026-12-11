---
license: apache-2.0
base_model: Qwen/Qwen3.5-4B
library_name: peft
pipeline_tag: text-generation
language:
  - en
  - hi
  - mr
tags:
  - lora
  - information-extraction
  - document-understanding
  - insurance
  - healthcare
  - india
  - hinglish
  - marathi
  - ocr
datasets:
  - devanxh/claimsense-health-claims
---

# ClaimSense: Indian health-insurance document extractor (Qwen3.5-4B LoRA)

ClaimSense turns the **OCR text** of an Indian hospital bill, discharge summary, pharmacy bill, lab report,
IRDAI claim form or cashless pre-authorisation into **one JSON object**: patient, hospital, policy and claim
numbers, dates, diagnoses (with ICD-10 when written), procedures, line items and amounts. It reads documents in
**English, Hindi, Marathi and Hinglish**, including the boxed block letters of the standard IRDAI claim
forms.

It is a LoRA adapter for [Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B), trained with
[Adaption Labs](https://adaptionlabs.ai) AutoScientist on data generated with Adaptive Data and validated with
our own checks. Marathi was added with Adaption Localize. It was built for the Adaptive Intelligence Challenge (Adaption × HackCulture, Dec 2026).

> It does **not** do OCR (give it text, not images) and it does **not** decide claims. It extracts what the
> document says, and returns `null` when the document doesn't say it.

## Results

Scored on **90 hand-written test documents that were never seen in training**, written outside the
data-generation pipeline. Greedy decoding on a Kaggle T4, with the OCR pre-processor (`normalize_ocr.py`) on.
Field-level micro F1, where every field and list item counts.

| Test set | Docs | Base Qwen3.5-4B | **ClaimSense** |
|---|---|---|---|
| Original: bills, summaries, claim forms, lab and pharmacy | 60 | 0.887 | **0.988** |
| Hard: IRDAI boxed forms, multi-page bills, OCR-garbled summaries | 16 | 0.859 | **0.983** |
| Holdout: claim layouts used nowhere in training | 6 | 0.922 | **0.974** |
| Marathi | 8 | 0.643 | **0.987** |
| **All** | **90** | **0.864** | **0.986** |

| All 90 docs | Base | ClaimSense |
|---|---|---|
| Valid JSON | 100% | 100% |
| Values invented (filled where the answer is empty) | 6.5% | **1.9%** |
| Names/cities not written in the document | 12.7% | **0%** |
| English (39) | 0.944 | 0.989 |
| Hindi (20) | 0.776 | **0.994** |
| Hinglish (21) | 0.871 | 0.971 |
| Marathi (8) | 0.643 | **0.987** |

Paired comparison over documents: ClaimSense is better on 74, worse on 2 and tied on 14. The 95% bootstrap
interval for the F1 gain is **+9.5 to +15.1 points**. On Marathi the base model labels every document Hindi
and transliterates most names into Latin script ("Mangal Vitthal Jadhav" for "मंगल विठ्ठल जाधव"); ClaimSense
keeps them as written.

Per field (all 90, base → ClaimSense): line items 0.74 → 0.98 · net payable 0.77 → 0.98 · hospital city
0.74 → 0.99 · hospital name 0.76 → 0.98 · language 0.66 → 0.99 · patient name 0.87 → 1.00 · claim number
0.80 → 1.00 · diagnoses 0.93 → 0.98 · total 1.00 → 1.00.

### What each step bought (ablations)

Every run used the same base, the same AutoScientist search and the same test documents. Only the data changed.

| Run | Training data | Original 60 | Hard 16 | Marathi 8 | Invented names |
|---|---|---|---|---|---|
| Base | none | 0.887 | 0.864 | 0.643 | 6.0% |
| 2 | 4,961 generated rows, 3 languages | 0.960 | 0.926 | – | 0% |
| 4a | same rows, label bugs fixed (titles, guessed gender, phantom discounts) | 0.961 | – | – | 1.7% |
| 4b | + 1,216 targeted rows (strongly Hindi, hard cases) | 0.974 | – | – | **5.0%** |
| 5 | 4b minus 468 rows with transliterated names | 0.988 | 0.952 | – | 0% |
| 6 | 5 + 700 template-generated IRDAI forms | 0.985 | 0.983 | 0.899 | 0% |
| **7** | **6 + 609 Marathi rows from Adaption Localize** | **0.988** | **0.983** | **0.987** | **0%** |

- Fixing labels alone did nothing measurable (run 4a). The targeted data helped, but it also taught the model to
  transliterate Hindi names ("प्रिया चौहान" → "K. Priya Choudhary"), which a single F1 number hides. Filtering
  those rows (run 5) kept the gain and removed the regression.
- The OCR pre-processor alone took run 5 from 0.913 to 0.946 on the hard set by fixing boxed names and a 10×
  amount error. The generated forms (run 6) fixed tick boxes and form traps: hallucination on the hard set fell
  from 10.6% to 3.0%.
- Marathi (run 7): run 6 already read Marathi documents well but labelled them Hindi, and missed some Marathi
  wording (an advance deposit read as net payable). 609 localized rows fixed both, with no other language
  getting worse.
- Scores vary by about ±0.01 between Kaggle runs because of GPU batching.

## Usage

```python
# pip install "transformers>=4.57" peft accelerate torch
# download system_prompt.txt, normalize_ocr.py and example.py from this repo, then:
from example import extract
print(extract(open("bill.txt").read()))
```

`example.py` loads the base with `AutoModelForImageTextToText`, because the adapter was trained on Qwen3.5's full
model class. It applies the chat template with `enable_thinking=False` and decodes greedily. Prompt format: the
system instructions, then `"\n\nDocument:\n"`, then the text, all in one user turn. Run the document through
`normalize_ocr.normalize()` first.

### Output

```json
{"document_type": "hospital_bill", "language": "en",
 "patient": {"name": "Sunita Devi", "age": 45, "gender": "female"},
 "hospital": {"name": "Ganga Seva Nursing Home", "city": "Bhagalpur"},
 "policy_number": null, "claim_number": null,
 "admission_date": "2026-11-14", "discharge_date": "2026-11-18",
 "diagnoses": [{"description": "Dengue fever with thrombocytopenia", "icd10": null}], "procedures": [],
 "line_items": [{"description": "Room charges", "category": "room", "quantity": 4, "amount": 6000}, "..."],
 "total_amount": 13150, "discount": null, "net_payable": 13150, "currency": "INR"}
```

Conventions:
- **Names, cities and line items:** kept as written (OCR slips fixed, titles like Smt./श्रीमती dropped, not
  transliterated).
- **Diagnoses and procedures:** written in English. ICD-10 only when it appears in the document. Hedged
  diagnoses get the prefix "Probable". Procedures are surgical or interventional only.
- **net_payable:** the total minus any discount. Advance, deposit, TPA and balance lines are not net payable.
- **Gender:** only if the document states or implies it.

## Training

- **Data:** 6,890 rows, published as [devanxh/claimsense-health-claims](https://huggingface.co/datasets/devanxh/claimsense-health-claims).
  - **Adaption Invent a Dataset:** 4,666 documents in English, Hindi and Hinglish.
  - **Adaption, targeted:** 915 strongly Hindi and hard-case documents, generated after the first benchmark.
  - **Template-generated:** 700 forms that fill the real IRDAI Part A, B and C layouts with fictional values,
    so their labels are exact.
  - **Adaption Localize, Marathi:** 609 documents. Localize translated the text; the labels were rebuilt from
    the verified source row (`scripts/merge_localized.py`), taking only names and line-item text from the
    Marathi version, because Localize also translated diagnoses and reformatted dates.

  Every row passes our validation:
  - JSON schema and enums
  - line items add up to the total
  - every amount, ID and name appears in the document
  - language label computed from the text (script share, and Marathi vs Hindi by distinctive words)
  - no titles on names, no gender guessed from a name, no transliterated names
  - no test-set names
- **Method:** LoRA r=64 (alpha 128, dropout 0.1) on q, k, v, o, gate, up and down projections. 2 epochs,
  learning rate 1.5e-4 with cosine schedule and 10% warmup. Instruction tuning, so loss is on the completion only.
  Settings were chosen by Adaption AutoScientist across 3 rounds.
- **Data analysis:** we checked the training set's language, document-type, line-item, amount and city
  distributions with Adaption Visualize. The charts are in the [dataset card](https://huggingface.co/datasets/devanxh/claimsense-health-claims).
- **Compute:** Adaption AutoScientist for training (0 credits). Kaggle T4 ×2 for evaluation.
  About 670 Adaption credits went on data generation, about 8 of them on Marathi.

## Limitations

- **Synthetic training data and hand-written test data.** No real patient documents were used: real ones are
  confidential and not legally publishable. Real scans are noisier, longer and more varied. Validate on your
  own documents before relying on it.
- **OCR styles:** handles text OCR'd from boxed forms when the letters are spaced (`K U L K A R N I`).
  Pipe-separated boxes (`|K|U|L|`) mostly work, but word spacing can be lost.
- **Remaining error types:**
  - a bare "Date" on a day-care bill read as admission and discharge dates
  - a deposit balance taken as net payable
  - a neighbourhood given instead of the city
  - OCR O/0 slips copied into IDs (policy number F1 0.97)
- **Test-set scale:** 90 documents, so per-language numbers for Marathi (8), Hindi (20) and mixed (2) have wide
  uncertainty. The Marathi test documents and the Marathi word list were written by a non-native speaker.
- **Not for automated claim decisions.** Use it to pre-fill and speed up human review.

## Files

| File | What |
|---|---|
| `adapter_model.safetensors`, `adapter_config.json` | LoRA weights (r=64) |
| `system_prompt.txt` | The instructions the model was trained with. Use them verbatim. |
| `normalize_ocr.py` | OCR pre-processor for boxed block letters |
| `example.py` | Loading and inference |

Code, data pipeline and benchmark: [github.com/Devanxh/claimsense](https://github.com/Devanxh/claimsense)

## License

Adapter and code: Apache-2.0 (same as the base model). Dataset: CC-BY-4.0. All patients, bills and numbers in
the data are fictional. Some generated training documents use real hospital or insurer names as setting only.
