---
license: cc-by-4.0
language:
  - en
  - hi
  - mr
task_categories:
  - text-generation
  - token-classification
tags:
  - information-extraction
  - insurance
  - healthcare
  - india
  - hinglish
  - marathi
  - ocr
  - synthetic
size_categories:
  - 1K<n<10K
configs:
  - config_name: default
    data_files:
      - split: train
        path: train.jsonl
      - split: test_original
        path: test_original.jsonl
      - split: test_hard
        path: test_hard.jsonl
      - split: test_holdout
        path: test_holdout.jsonl
      - split: test_marathi
        path: test_marathi.jsonl
---

# ClaimSense data: Indian health-insurance documents → JSON

This dataset pairs **OCR-style text** of Indian medical and health-insurance documents with a **verified JSON
extraction** of each one. The documents are hospital bills, discharge summaries, pharmacy bills, lab reports,
IRDAI claim forms and cashless pre-authorisations, in English, Hindi, Marathi and Hinglish. It is the data
behind the [ClaimSense model](https://huggingface.co/devanxh/ClaimSense-Qwen3.5-4B).

**Every document is fictional.** No real patient, hospital record or claim was used: all people, bills, policy
and claim numbers and amounts are invented. The generated training documents sometimes use the *names* of real
Indian hospital chains, insurers and TPAs as setting. Those documents are not theirs and say nothing about them.
The hand-written test documents use only invented organisations.

## Splits

| Split | Rows | What |
|---|---|---|
| `train` | 6,890 | Generated documents and labels that passed validation: what the released model was trained on (contact emails and phone numbers masked) |
| `test_original` | 60 | Hand-written test documents: all 6 document types, all languages |
| `test_hard` | 16 | Hand-written, harder: boxed IRDAI forms, multi-page bills, garbled OCR, near-miss values |
| `test_holdout` | 6 | Hand-written claim layouts that appear nowhere in training (TPA, employer, pre-auth enhancement, pipe-boxed OCR) |
| `test_marathi` | 8 | Hand-written Marathi documents: bills, discharge summaries, pharmacy, lab, claim form, certificate |

Training rows by source:
- **`adaption_invent`** (4,666): generated with Adaption *Invent a Dataset* from a detailed spec.
- **`adaption_invent_targeted`** (915): a second batch aimed at weaknesses found in benchmarking: strongly
  Hindi documents and harder cases.
- **`template_irdai_forms`** (700): the real IRDAI Part A, B and C claim-form layouts filled with random
  fictional values by `scripts/gen_forms.py`, so the labels are exact by construction. 60% are boxed OCR text,
  about a quarter carry Hindi labels.
- **`adaption_localize_marathi`** (609): English and Hindi rows translated to Marathi with Adaption *Localize*.
  Localize also translated the labels (diagnoses into Marathi, dates reformatted), so each label was rebuilt
  from its verified source row, keeping only the names, hospital, city and line-item text from the Marathi
  version (`scripts/merge_localized.py`). 609 of 836 localized rows passed.

Training rows by language: en 3,502 · hinglish 1,319 · hi 766 · mr 609 · mixed 694.

## Fields

Each row has: `id`, `source` (train only), `language`, `document_type`, `document` (the OCR text) and `label`
(the JSON). The label schema:

```text
document_type   hospital_bill | discharge_summary | pharmacy_bill | lab_report | claim_form | other
language        en | hi | hinglish | mixed    (computed from the script, not guessed)
patient         {name, age, gender}           name as written, titles dropped; gender only if stated/implied
hospital        {name, city}                  city from the hospital's own address
policy_number, claim_number
admission_date, discharge_date                ISO yyyy-mm-dd
diagnoses       [{description (English), icd10 (only if written)}]
procedures      [string]                      surgical / interventional only
line_items      [{description, category, quantity, amount}]
total_amount, discount, net_payable, currency
```

Anything the document doesn't state is `null` or `[]`.

## Dataset analysis with Adaption Visualize

We explored the training set in Adaption's *Visualize* by asking questions in plain language. Visualize analysed
a 5,000-row sample; its language and document-type shares match the full 6,890 rows to within 0.6 points.

| | |
|---|---|
| ![Language mix](https://raw.githubusercontent.com/Devanxh/claimsense/main/docs/visualize/01-language.png) | ![Line items per row](https://raw.githubusercontent.com/Devanxh/claimsense/main/docs/visualize/03-line-items.png) |
| ![Total amounts by document type](https://raw.githubusercontent.com/Devanxh/claimsense/main/docs/visualize/04-totals-by-doctype.png) | ![Most frequent hospital cities](https://raw.githubusercontent.com/Devanxh/claimsense/main/docs/visualize/05-cities.png) |

What it showed:
- **Language mix.** English is about half (50.8%), then Hinglish 19%, Hindi 11%, mixed 10%, Marathi 9%. Every
  document type appears in every language ([table](https://raw.githubusercontent.com/Devanxh/claimsense/main/docs/visualize/02-doctype-by-language.png)).
- **Document types are balanced:** hospital bills 24%, claim forms 22%, discharge summaries 20%, lab reports 15%,
  pharmacy bills 14%. "Other" (certificates and letters) is thin at 3%.
- **Line items.** 31% of rows have none (discharge summaries, most lab reports); 92% have six or fewer; the
  longest bill has 22. Very long itemised bills are rare, and one of the model's remaining errors on the hard
  test set is a long multi-page bill.
- **Amounts look realistic.** Median totals: claim forms ₹92,242, hospital bills ₹27,000, lab reports ₹1,200,
  pharmacy bills ₹500.
- **Cities.** 404 distinct values, led by large metros (New Delhi, Hyderabad, Chennai, Mumbai, Bangalore).
  The same city appears under different spellings and scripts (Delhi / New Delhi, Jaipur / जयपुर) because
  labels keep the city as written; normalise downstream if you aggregate by city. 8% of rows have no city.
- **Drill-down.** Clicking through one city (Indore, [chart](https://raw.githubusercontent.com/Devanxh/claimsense/main/docs/visualize/06-drilldown-indore.png)) showed the same
  mix of document types as the whole set, so no city is dominated by one template.

## How the training labels were checked

Generated labels are not trusted as they arrive. Of 6,600 rows that Adaption generated, **5,587 passed** these
checks (`scripts/build_sft.py`). The 700 template forms and the Marathi rows were added after, through the same checks:
- valid JSON, required keys present, enum values allowed
- line items add up to the stated total, and the total minus any discount equals net payable
- every amount, policy and claim number, date and name actually appears in the document. Digits can be
  Devanagari, Indian-grouped or boxed.
- `language` recomputed from the text: the share of Devanagari script, and Marathi vs Hindi by words only one
  of them uses
- titles stripped from names; gender removed when nothing in the document implies it; a discount of 0 or a
  quantity of 1 removed when the document doesn't show it
- rows dropped where a Latin-script name isn't written in the document (transliterated names): 468 rows
- rows dropped that mention any test-set patient name

## Test sets

The 90 test documents were written by hand, outside the generation pipeline, with labels checked line by line.
None of their names appear in the training data. The harness that scores them (field-level micro F1, paired
bootstrap, hallucination and invented-name rates) is in the GitHub repo.

## Limitations

- **Real organisation names appear in synthetic documents** (see above). Don't treat any row as a record of those
  organisations.
- **Synthetic.** Real scans are noisier and more varied. The test sets are hand-written to be realistic but
  are not real claims either.
- **Thin spots** (from the Visualize analysis above): "other" documents are 3% of rows, and bills with more
  than 10 line items are under 1%.
- **Coverage is uneven:** Indian private-hospital and IRDAI formats only, mostly North and West Indian names
  and cities, and Hindi and Marathi as the only Indic languages. The Marathi test documents were written by
  a non-native speaker.
- **Imperfect labels:** the Adaption-generated labels passed automatic checks but were not all reviewed by
  hand, so some errors remain.

## License

CC-BY-4.0. Generated with [Adaption Labs](https://adaptionlabs.ai) for the Adaptive Intelligence Challenge
(Adaption × HackCulture, Dec 2026). Code: [github.com/Devanxh/claimsense](https://github.com/Devanxh/claimsense).
