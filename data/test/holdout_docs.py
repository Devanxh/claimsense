#!/usr/bin/env python3
"""Holdout layouts (o01-o06): claim documents whose layout the model has NOT been trained on.

The form generator (scripts/gen_forms.py) trains on the IRDAI Part A/B/C layouts, so the hard set
(h01-h16, which uses those layouts) is no longer a fully unseen-layout test. These six use other
insurer / TPA / employer formats and one OCR style the pre-processor does not join (pipe-separated
boxes), so the final numbers include documents nothing in the pipeline was tuned on.

Conventions as in hard_docs.py. All people, hospitals, insurers and numbers are fictional.

  python3 data/test/holdout_docs.py   -> writes gold_holdout.jsonl
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import test_docs as td  # noqa: E402

td.DOCS.clear()
add = td.add

add("o01", "en", "claim_form", """
CAREWELL TPA SERVICES PVT LTD                     MEMBER CLAIM FORM (REIMBURSEMENT)
Insurer: NAVYA HEALTH INSURANCE                  Claim Intimation Date: 04-Dec-2026
+--------------------------------------+-------------------------------------------+
| Proposer / Insured Member Name       | Arvind Sitaram Phadke                     |
| Member ID (as per e-card)            | NHI-883012-01                             |
| Policy No.                           | NHI/FLT/2026/883012                       |
| Patient Name (as per e-card)         | Sunanda Arvind Phadke                     |
| Relationship with Proposer           | Wife                                      |
| Patient Age                          | 58                                        |
| Hospital Name & Address              | Ratnadeep Hospital, 22 Tilak Road,        |
|                                      | Satara - 415001                           |
| Date of Hospitalisation              | 21-Nov-2026                               |
| Date of Discharge                    | 25-Nov-2026                               |
| Nature of Illness / Diagnosis        | Acute pyelonephritis, right               |
| Surgery / Procedure, if any          | None                                      |
| Claim Amount (Rs.)                   | 1,12,450                                  |
|   - Hospital bill                    | 1,04,800                                  |
|   - Pre-hospitalisation (30 days)    | 7,650                                     |
| Bank A/c (for NEFT)                  | XXXXXX4471 / Saraswat Bank, Satara        |
+--------------------------------------+-------------------------------------------+
I declare that the above information is true.        Signature: (sd) A. S. Phadke   Place: Pune
""", name="Sunanda Arvind Phadke", age=58, gender="female", hosp="Ratnadeep Hospital", city="Satara",
    policy="NHI/FLT/2026/883012", adm="2026-11-21", dis="2026-11-25",
    dx=[("Acute pyelonephritis, right", None)],
    items=[("Hospital bill", "other", None, 104800), ("Pre-hospitalisation", "other", None, 7650)],
    total=112450)

add("o02", "en", "claim_form", """
NORTHSTAR LOGISTICS LTD  -  HR / GROUP MEDICLAIM CELL
EMPLOYEE MEDICAL CLAIM SUBMISSION (Group Policy No. SAH/GMC/2026/004417)
Employee Name : Prashant Lele            Employee Code : NSL-20931     Dept : Warehouse Ops
Claim for     : Self [ ]  Spouse [ ]  Son [X]  Daughter [ ]  Parent [ ]
Dependent / Patient Name : Aarush Lele                Age : 11 yrs
Treatment taken at : Kalwa Children's Hospital, Thane
Admission : 14/11/2026      Discharge : 17/11/2026
Ailment : Dengue fever with thrombocytopenia
Expense summary:                                    Amount (Rs)
    Hospital final bill                                41,300
    Medicines purchased outside (pre-hosp)              2,180
    Diagnostic tests (pre-hosp)                         1,650
                                     Total claimed     45,130
Previous claims this policy year: 1 (Claim Ref SAH/CL/26/11873 - settled)
HR verification: Employee on rolls since 2019. Forwarded to TPA on 22/11/2026.
""", name="Aarush Lele", age=11, gender="male", hosp="Kalwa Children's Hospital", city="Thane",
    policy="SAH/GMC/2026/004417", adm="2026-11-14", dis="2026-11-17",
    dx=[("Dengue fever with thrombocytopenia", None)],
    items=[("Hospital final bill", "other", None, 41300), ("Medicines purchased outside (pre-hosp)", "pharmacy", None, 2180),
           ("Diagnostic tests (pre-hosp)", "investigation", None, 1650)],
    total=45130)

add("o03", "hinglish", "claim_form", """
SAHAJ GENERAL INSURANCE - CLAIM FORM (hand filled, scanned)
Policy no: SAH/IND/2026/71O233   [policy holder ne likha: "71O233" - O nahi 0 hai]
Mareez ka naam: Rukhsana Begum       Umar: 6l saal       Aurat
Hospital: Al-Shifa Nursing Home, Old City, Hyderabad
Bharti ki tareekh: O3/12/2O26        Chhutti: O6/12/2O26
Bimari: Mareez ko 4 din se tez bukhar aur sardi-khansi thi, saans phool rahi thi. Doctor ne
bola nimonia hai (Community acquired pneumonia). Pehle se sugar ki bimari hai (Type 2 DM).
Operation: koi nahi
Kharcha:
   Hospital bill ...................... 38,6OO
   Dawai (bahar se) ................... 3,24O
   Kul .............................. 41,84O
Hastakshar: (angutha nishaan)  Beta: Imran
""", name="Rukhsana Begum", age=61, gender="female", hosp="Al-Shifa Nursing Home", city="Hyderabad",
    policy="SAH/IND/2026/710233", adm="2026-12-03", dis="2026-12-06",
    dx=[("Community acquired pneumonia", None), ("Type 2 diabetes mellitus", None)],
    items=[("Hospital bill", "other", None, 38600), ("Dawai (bahar se)", "pharmacy", None, 3240)],
    total=41840)

add("o04", "hi", "claim_form", """
प्रतिपूर्ति दावा प्रपत्र
बीमा कंपनी: प्रकाश मेडिक्लेम कंपनी
पॉलिसी संख्या: PMC/FAM/2026/330918
बीमाधारक का नाम: हरिशंकर पाल
रोगी का नाम: कमला पाल          संबंध: माता          आयु: ७४ वर्ष
अस्पताल का नाम व पता: मातृछाया अस्पताल, सिविल लाइंस, प्रयागराज
भर्ती दिनांक: १८/११/२०२६          छुट्टी दिनांक: २४/११/२०२६
रोग का विवरण: बाएँ कूल्हे की हड्डी का फ्रैक्चर (गिरने से)
की गई शल्य क्रिया: बाएँ कूल्हे का हेमीआर्थ्रोप्लास्टी ऑपरेशन
दावा राशि का विवरण:
    अस्पताल का बिल ............... ₹ १,४२,०००
    भर्ती से पहले की जाँच .......... ₹ ४,८००
    कुल दावा राशि ................. ₹ १,४६,८००
पिछले चार वर्षों में भर्ती: हाँ, २०२४ में मोतियाबिंद का ऑपरेशन
घोषणा: उपरोक्त जानकारी सत्य है।    दिनांक: ०२/१२/२०२६
""", name="कमला पाल", age=74, gender="female", hosp="मातृछाया अस्पताल", city="प्रयागराज",
    policy="PMC/FAM/2026/330918", adm="2026-11-18", dis="2026-11-24",
    dx=[("Fracture of left hip", None)], proc=["Hemiarthroplasty of left hip"],
    items=[("अस्पताल का बिल", "other", None, 142000), ("भर्ती से पहले की जाँच", "investigation", None, 4800)],
    total=146800)

add("o05", "en", "claim_form", """
REQUEST FOR ENHANCEMENT OF CASHLESS AUTHORISATION
To: Medifast TPA  |  Insurer: Bharat Raksha Health Insurance
Hospital: Unity Heart & Vascular Centre, Mangaluru - 575002      Rohini ID: 8900080331207
Patient: Mr. Dinesh Kamath     Age/Sex: 63/M     Policy No: BRH/SNR/2026/550127
Initial Pre-auth No: PA-26-771092       Initial approved amount: Rs 1,50,000
Date of admission: 01/12/2026            Expected date of discharge: 07/12/2026
Diagnosis: Acute inferior wall STEMI (I21.1); Cardiogenic shock (R57.0)
Procedure done: Primary PTCA with 2 drug eluting stents to RCA (01/12/2026)
Reason for enhancement: Prolonged ICU stay (IABP support x 3 days), 2nd stent.
Revised estimate:
   PTCA package (incl. 1 stent) ................ 1,50,000
   Additional stent (DES) ...................... 42,000
   ICU charges (3 extra days x 9,500) .......... 28,500
   IABP (balloon + consumables) ................ 65,000
   Medicines ................................... 24,500
   Revised total estimate ...................... 3,10,000
Enhancement requested: Rs 1,60,000
""", name="Dinesh Kamath", age=63, gender="male", hosp="Unity Heart & Vascular Centre", city="Mangaluru",
    policy="BRH/SNR/2026/550127", adm="2026-12-01",
    dx=[("Acute inferior wall STEMI", "I21.1"), ("Cardiogenic shock", "R57.0")],
    proc=["Primary PTCA with 2 drug eluting stents to RCA"],
    items=[("PTCA package (incl. 1 stent)", "procedure", None, 150000), ("Additional stent (DES)", "consumables", None, 42000),
           ("ICU charges", "room", 3, 28500), ("IABP (balloon + consumables)", "consumables", None, 65000),
           ("Medicines", "pharmacy", None, 24500)],
    total=310000)

add("o06", "en", "claim_form", """
CLAIM FORM - PART B (HOSPITAL)            [scanned; boxes read with separators]
a) Name of the hospital: |S|H|R|E|E| |S|A|I| |K|R|U|P|A| |H|O|S|P|I|T|A|L|
b) Hospital ID: |H|S|P|3|3|0|1|7|8|     c) Type of Hospital: Network [ ] Non Network [X]
d) Name of the treating doctor: |W|A|G|H|M|A|R|E| |S|N|E|H|A|L|
a) Name of the Patient: |T|A|M|B|E| |G|A|N|E|S|H|
c) Gender: Male [X] Female [ ]     d) Age: Years |4|1|
f) Date of Admission: |0|8|/|1|1|/|2|6|     h) Date of Discharge: |1|0|/|1|1|/|2|6|
m) Total claimed amount: |5|8|9|0|0|
i. Primary Diagnosis: K35.80  ACUTE APPENDICITIS
i. Procedure 1: 0DTJ4ZZ  LAPAROSCOPIC APPENDICECTOMY
d) Pre-authorization obtained: Yes [ ] No [X]   f) Reason: Non network hospital, reimbursement
ADDITIONAL DETAILS IN CASE OF NON NETWORK HOSPITAL
a) Address of the Hospital: |1|2|,| |S|T|A|T|I|O|N| |R|O|A|D|
   City: |L|A|T|U|R|     State: |M|A|H|A|R|A|S|H|T|R|A|
""", name="Tambe Ganesh", age=41, gender="male", hosp="Shree Sai Krupa Hospital", city="Latur",
    adm="2026-11-08", dis="2026-11-10",
    dx=[("Acute appendicitis", "K35.80")], proc=["Laparoscopic appendicectomy"],
    total=58900)


def main():
    out = HERE / "gold_holdout.jsonl"
    with open(out, "w", encoding="utf-8") as fh:
        for d in sorted(td.DOCS, key=lambda d: d["id"]):
            fh.write(json.dumps(d, ensure_ascii=False) + "\n")
    print(f"wrote {len(td.DOCS)} docs -> {out.name}")


if __name__ == "__main__":
    main()
