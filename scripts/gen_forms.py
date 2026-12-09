#!/usr/bin/env python3
"""Template-generated training rows for the standard IRDAI health claim forms.

Fills the real printed layouts (Part A by the insured, Part B by the hospital, Part C cashless
pre-authorisation) with random fictional values, so every label is correct by construction and no
credits are spent. Covers what the hard test set showed the model can't read yet:
  - boxed block letters as OCR returns them ("K U L K A R N I", "1 8 4 5 0 0", "1 4 | 1 0 | 2 6")
  - tick boxes ("Male [ ] Female [X]")
  - traps: policyholder vs patient, another insurer's policy number, a past hospitalisation's
    diagnosis, date disease first detected, certificate / pre-auth / hospital-ID / FIR numbers that are
    not claim numbers, the insured's address city vs the hospital's city, the cash-benefit block
Layout variants: raw boxed OCR (60%), boxed text after scripts/normalize_ocr.py (20%), plain filled
form (20%); 25% of forms carry Hindi labels next to the English ones.

  python3 scripts/gen_forms.py --n 700 --seed 7 --out data/raw/forms_700.jsonl
Rows have prompt (document) and completion (JSON); run them through build_sft.py like any other batch.
"""
import argparse
import json
import random
import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from normalize_ocr import normalize  # noqa: E402

FIRST_M = ["Anand", "Bhaskar", "Chandrakant", "Dinesh", "Gopal", "Harish", "Ishwar", "Jagdish", "Kamlesh",
           "Lokesh", "Madhukar", "Narendra", "Omkar", "Prakash", "Raghav", "Sanjay", "Tushar", "Umesh",
           "Vinayak", "Yogesh", "Abhijit", "Biswajit", "Debasish", "Gautam", "Hemant", "Jayant", "Kiran",
           "Mahesh", "Nitin", "Pradeep", "Rajendra", "Subhash", "Tarun", "Vijay", "Zubair", "Farhan",
           "Imtiaz", "Joseph", "Thomas", "Baldev", "Kuldeep", "Ravindra", "Srinivas", "Venkatesh", "Murali"]
FIRST_F = ["Anjali", "Bhavana", "Chitra", "Deepa", "Gauri", "Hema", "Indu", "Jyoti", "Kavita", "Lata",
           "Madhuri", "Nalini", "Padma", "Rekha", "Shobha", "Tejaswini", "Usha", "Vandana", "Yamini",
           "Aparna", "Damayanti", "Kalpana", "Manisha", "Nandini", "Pallavi", "Rupali", "Sangeeta",
           "Shabana", "Nasreen", "Mary", "Gracy", "Harpreet", "Manjit", "Lakshmi", "Saroja", "Vasanthi"]
SURNAMES = ["Joshi", "Kulkarni", "Deshmukh", "Patwardhan", "Bhosale", "Chavan", "Mehta", "Shah", "Trivedi",
            "Pandya", "Agarwal", "Bansal", "Goyal", "Mittal", "Srivastava", "Tripathi", "Dubey", "Mishra",
            "Chatterjee", "Banerjee", "Mukherjee", "Ghosh", "Bose", "Nair", "Menon", "Pillai", "Iyer",
            "Reddy", "Naidu", "Rao", "Gowda", "Hegde", "Shetty", "Ansari", "Qureshi", "Siddiqui", "Khan",
            "Fernandes", "D'Souza", "Kurian", "Gill", "Sandhu", "Dhillon", "Rathore", "Chauhan", "Solanki"]
HOSP_A = ["Sanjeevani", "Arogya", "Jeevan Rekha", "Lifeline", "Suraksha", "Shubham", "Vatsalya", "Prerana",
          "Sahyog", "Navjeevan", "Matrubhumi", "Krishna", "Siddhivinayak", "Annapurna", "Dhanvantari",
          "Kaveri", "Godavari", "Narmada", "Ganga", "Himalaya", "Sahyadri Valley", "Coastal", "Deccan",
          "Malwa", "Bundelkhand", "Kalinga", "Brahmaputra", "Konark", "Vindhya", "Aravali"]
HOSP_B = ["Hospital", "Multispeciality Hospital", "Nursing Home", "Medical Centre", "Memorial Hospital",
          "Hospital & Research Centre", "Superspeciality Hospital", "Healthcare", "Medical Institute"]
CITIES = [("Pune", "Maharashtra", "411"), ("Nagpur", "Maharashtra", "440"), ("Nashik", "Maharashtra", "422"),
          ("Indore", "Madhya Pradesh", "452"), ("Bhopal", "Madhya Pradesh", "462"), ("Jaipur", "Rajasthan", "302"),
          ("Udaipur", "Rajasthan", "313"), ("Lucknow", "Uttar Pradesh", "226"), ("Kanpur", "Uttar Pradesh", "208"),
          ("Varanasi", "Uttar Pradesh", "221"), ("Patna", "Bihar", "800"), ("Ranchi", "Jharkhand", "834"),
          ("Kolkata", "West Bengal", "700"), ("Bhubaneswar", "Odisha", "751"), ("Guwahati", "Assam", "781"),
          ("Hyderabad", "Telangana", "500"), ("Vijayawada", "Andhra Pradesh", "520"), ("Chennai", "Tamil Nadu", "600"),
          ("Madurai", "Tamil Nadu", "625"), ("Bengaluru", "Karnataka", "560"), ("Mysuru", "Karnataka", "570"),
          ("Kochi", "Kerala", "682"), ("Thrissur", "Kerala", "680"), ("Ahmedabad", "Gujarat", "380"),
          ("Surat", "Gujarat", "395"), ("Ludhiana", "Punjab", "141"), ("Chandigarh", "Chandigarh", "160"),
          ("Dehradun", "Uttarakhand", "248"), ("Raipur", "Chhattisgarh", "492"), ("Goa", "Goa", "403")]
INSURERS = [("Bharat Raksha Health Insurance", "BRH"), ("Suraksha General", "SGI"), ("Navya Health Insurance", "NHI"),
            ("Sahaj General Insurance", "SAH"), ("Prakash Mediclaim Co", "PMC")]
# (diagnosis, ICD-10, procedure or None, PCS-like code, maternity, injury)
CASES = [
    ("Acute appendicitis", "K35.80", "Laparoscopic appendicectomy", "0DTJ4ZZ", False, False),
    ("Calculus of gallbladder with acute cholecystitis", "K80.00", "Laparoscopic cholecystectomy", "0FT44ZZ", False, False),
    ("Calculus of ureter", "N20.1", "Ureteroscopic lithotripsy (URSL)", "0TF78ZZ", False, False),
    ("Senile cataract", "H25.9", "Phacoemulsification with IOL implantation", "08RJ3JZ", False, False),
    ("Inguinal hernia", "K40.90", "Laparoscopic inguinal hernia repair with mesh", "0YQ54ZZ", False, False),
    ("Primary osteoarthritis of knee", "M17.11", "Total knee replacement", "0SRC0J9", False, False),
    ("Acute ST elevation myocardial infarction", "I21.3", "PTCA with drug eluting stent", "027034Z", False, False),
    ("Fracture of neck of femur", "S72.00", "Hemiarthroplasty of hip", "0SRR0J9", False, True),
    ("Fracture of shaft of tibia", "S82.2", "Intramedullary interlocking nailing of tibia", "0QSG04Z", False, True),
    ("Fracture of lower end of radius", "S52.5", "Open reduction and internal fixation of distal radius", "0PSJ04Z", False, True),
    ("Obstructed labour", "O66.9", "Lower segment caesarean section (LSCS)", "10D00Z1", True, False),
    ("Single spontaneous delivery", "O80", "Normal vaginal delivery", "10E0XZZ", True, False),
    ("Dengue fever", "A90", None, None, False, False),
    ("Typhoid fever", "A01.0", None, None, False, False),
    ("Plasmodium falciparum malaria", "B50.9", None, None, False, False),
    ("Community acquired pneumonia", "J18.9", None, None, False, False),
    ("Acute gastroenteritis with dehydration", "A09", None, None, False, False),
    ("Acute exacerbation of COPD", "J44.1", None, None, False, False),
    ("Type 2 diabetes mellitus with ketoacidosis", "E11.10", None, None, False, False),
    ("Urinary tract infection", "N39.0", None, None, False, False),
    ("Cerebral infarction", "I63.9", None, None, False, False),
    ("Haemorrhoids", "K64.9", "Stapler haemorrhoidopexy", "0DBP8ZZ", False, False),
    ("Fibroid uterus", "D25.9", "Total laparoscopic hysterectomy", "0UT94ZZ", False, False),
    ("Benign prostatic hyperplasia", "N40.1", "Transurethral resection of prostate (TURP)", "0VT08ZZ", False, False),
]
COMORB = [("Type 2 diabetes mellitus", "E11.9"), ("Essential hypertension", "I10"), ("Hypothyroidism", "E03.9"),
          ("Chronic kidney disease", "N18.9"), ("Bronchial asthma", "J45.909")]
PAST_DX = ["Acute calculous cholecystitis", "Community acquired pneumonia", "Dengue fever", "Fracture of radius",
           "Typhoid fever", "Renal colic", "Viral fever with thrombocytopenia", "Acute gastroenteritis"]

HI = {  # Hindi labels for the bilingual variant
    "Policy No": "पॉलिसी संख्या", "Name": "नाम", "Address": "पता", "City": "शहर", "State": "राज्य",
    "Gender": "लिंग", "Age": "आयु", "Date of Admission": "भर्ती की तिथि", "Date of Discharge": "छुट्टी की तिथि",
    "Name of the hospital": "अस्पताल का नाम", "Name of the Patient": "मरीज़ का नाम", "Total": "कुल",
    "Primary Diagnosis": "मुख्य निदान", "Additional Diagnosis": "अतिरिक्त निदान", "Procedure 1": "प्रक्रिया 1",
    "Total claimed amount": "कुल दावा राशि", "Date of Birth": "जन्म तिथि", "Relationship to Primary insured": "बीमित से संबंध",
    "Name of Hospital where Admitted": "भर्ती अस्पताल का नाम", "Diagnosis": "निदान",
}


class Form:
    def __init__(self, rng, style, hindi):
        self.rng, self.style, self.hindi = rng, style, hindi

    def box(self, s):
        """How a filled box value looks after OCR."""
        s = str(s).upper()
        if self.style == "plain":
            return s
        return "   ".join(" ".join(w) for w in s.split(" "))

    def money(self, v):
        if self.style == "plain":
            return f"{v:,}" if self.rng.random() < 0.5 else str(v)
        return self.box(v)

    def date(self, d, sep="|"):
        if self.style == "plain":
            return d.strftime(self.rng.choice(["%d/%m/%Y", "%d-%m-%y", "%d.%m.%Y"]))
        dd, mm, yy = d.strftime("%d"), d.strftime("%m"), d.strftime("%y")
        return f"{self.box(dd)} {sep} {self.box(mm)} {sep} {self.box(yy)}"

    def tick(self, options, chosen):
        return "  ".join(f"{o} [{'X' if o == chosen else ' '}]" for o in options)

    def lab(self, s):
        return f"{HI[s]} / {s}" if self.hindi and s in HI else s


def person(rng, gender):
    first = rng.choice(FIRST_M if gender == "male" else FIRST_F)
    middle = rng.choice(FIRST_M) if rng.random() < 0.5 else None
    return rng.choice(SURNAMES), first, middle


def full(p):  # label form: SURNAME FIRST MIDDLE as written on the form, Title Case
    return " ".join(x for x in p if x).title().replace("D'Souza".title(), "D'Souza")


def gen_one(rng, i):
    kind = rng.choices(["A", "AB", "B", "C"], weights=[3, 3, 2, 2])[0]
    style = rng.choices(["boxed", "normalized", "plain"], weights=[6, 2, 2])[0]
    hindi = rng.random() < 0.25
    f = Form(rng, "boxed" if style == "normalized" else style, hindi)
    dx, icd, proc, pcs, maternity, injury = rng.choice(CASES)
    gender = "female" if maternity else rng.choice(["male", "female"])
    if maternity:
        age = rng.randint(21, 38)
    else:
        age = rng.randint(1, 85)
    if age < 22:
        rel = "Child"
    elif rng.random() < 0.4:
        rel = "Self"
    elif age >= 55 and not maternity:
        rel = rng.choice(["Spouse", "Father", "Mother"])
    else:
        rel = "Spouse"
    if rel in ("Father",):
        gender = "male"
    if rel in ("Mother",):
        gender = "female"
    pat = person(rng, gender)
    holder = pat if rel == "Self" else (pat[0], rng.choice(FIRST_M if rng.random() < 0.6 else FIRST_F), None)
    hcity, hstate, hpin = rng.choice(CITIES)
    icity, istate, ipin = (hcity, hstate, hpin) if rng.random() < 0.4 else rng.choice(CITIES)
    hosp = f"{rng.choice(HOSP_A)} {rng.choice(HOSP_B)}"
    insurer, code = rng.choice(INSURERS)
    policy = f"{code}/{rng.choice(['FAM', 'IND', 'SNR', 'GRP'])}/2026/{rng.randint(100000, 999999)}"
    adm = date(2026, 1, 1) + timedelta(days=rng.randint(0, 340))
    los = rng.randint(1, 8)
    dis = adm + timedelta(days=los)
    dob = date(adm.year - age, rng.randint(1, 12), rng.randint(1, 28))
    if (dob.month, dob.day) > (adm.month, adm.day):
        dob = date(dob.year - 1 if dob.year > 1940 else dob.year, dob.month, dob.day)
        age_shown = age
    age_shown = adm.year - dob.year - ((adm.month, adm.day) < (dob.month, dob.day))
    comorb = rng.sample(COMORB, rng.choice([0, 0, 1, 2])) if age > 35 else []
    network = rng.random() < 0.6
    other_ins = rng.random() < 0.35
    past = rng.random() < 0.35
    first_detected = adm - timedelta(days=rng.randint(0, 20))

    gold = {"document_type": "claim_form", "language": "en",
            "patient": {"name": None, "age": age_shown, "gender": gender},
            "hospital": {"name": hosp, "city": None}, "policy_number": None, "claim_number": None,
            "admission_date": adm.isoformat(), "discharge_date": dis.isoformat(),
            "diagnoses": [], "procedures": [], "line_items": [], "total_amount": None,
            "discount": None, "net_payable": None, "currency": "INR"}
    L = []

    def part_a():
        L.append(f"CLAIM FORM FOR HEALTH INSURANCE POLICIES OF {insurer.upper()} - PART A")
        L.append("TO BE FILLED IN BY THE INSURED      (To be filled in block letters)")
        L.append("DETAILS OF PRIMARY INSURED:")
        cert = f.box(f"EMP{rng.randint(100000, 999999)}") if policy.split('/')[1] == "GRP" else f.box(f"0{rng.randint(1, 5)}")
        L.append(f"a) {f.lab('Policy No')}: {f.box(policy)}      b) Sl. No/ Certificate No: {cert}")
        L.append(f"c) Company/ TPA ID No: {f.box('TPA-0' + str(rng.randint(10, 40)))}")
        L.append(f"d) {f.lab('Name')} : {f.box(' '.join(x for x in holder if x))}")
        L.append(f"e) {f.lab('Address')} : {f.box(str(rng.randint(1, 300)) + ', ' + rng.choice(['MG ROAD', 'STATION ROAD', 'CIVIL LINES', 'SHIVAJI NAGAR', 'GANDHI NAGAR']))}")
        L.append(f"   {f.lab('City')}: {f.box(icity)}     {f.lab('State')}: {f.box(istate)}     Pin Code: {f.box(ipin + str(rng.randint(100, 999)))}")
        L.append("DETAILS OF INSURANCE HISTORY:")
        L.append(f"a) Currently covered by any other Mediclaim / Health Insurance: {f.tick(['Yes', 'No'], 'Yes' if other_ins else 'No')}")
        if other_ins:
            oi, oc = rng.choice([x for x in INSURERS if x[0] != insurer])
            L.append(f"c) If yes, company name: {f.box(oi)}   Policy No. {f.box(f'{oc}/IND/2026/{rng.randint(100000, 999999)}')}")
            L.append(f"   Sum Insured (Rs.) {f.money(rng.choice([200000, 300000, 500000, 1000000]))}")
        L.append(f"d) Have you been hospitalized in the last four years since inception of the contract? {f.tick(['Yes', 'No'], 'Yes' if past else 'No')}")
        if past:
            L.append(f"   Date: {f.box(str(rng.randint(1, 12)).zfill(2))} | {f.box(str(rng.randint(22, 25)))}   {f.lab('Diagnosis')}: {rng.choice(PAST_DX).upper()}")
        L.append("DETAILS OF INSURED PERSON HOSPITALIZED:")
        L.append(f"a) {f.lab('Name')}: {f.box(' '.join(x for x in pat if x))}")
        L.append(f"b) {f.lab('Gender')}: {f.tick(['Male', 'Female'], gender.title())}   c) {f.lab('Age')}: years {f.box(str(age_shown).zfill(2))} months {f.box(str(rng.randint(0, 11)).zfill(2))}"
                 f"   d) {f.lab('Date of Birth')}: {f.date(dob)}")
        L.append(f"e) {f.lab('Relationship to Primary insured')}: {f.tick(['Self', 'Spouse', 'Child', 'Father', 'Mother'], rel)}")
        L.append("DETAILS OF HOSPITALIZATION:")
        L.append(f"a) {f.lab('Name of Hospital where Admitted')}: {f.box(hosp)}")
        L.append(f"c) Hospitalization due to: {f.tick(['Injury', 'Illness', 'Maternity'], 'Injury' if injury else ('Maternity' if maternity else 'Illness'))}")
        L.append(f"d) Date of Injury / Date Disease first detected / Date of Delivery: {f.date(first_detected)}")
        L.append(f"e) {f.lab('Date of Admission')}: {f.date(adm)}   f) Time: {f.box(str(rng.randint(0, 23)).zfill(2))} : {f.box(str(rng.randint(0, 59)).zfill(2))}"
                 f"   g) {f.lab('Date of Discharge')}: {f.date(dis)}")
        L.append("DETAILS OF CLAIM:")
        rows = [("Pre-hospitalization Expenses", rng.choice([0, rng.randint(800, 6000)])),
                ("Hospitalization Expenses", rng.randint(15000, 250000)),
                ("Post-hospitalization Expenses", rng.choice([0, 0, rng.randint(500, 5000)])),
                ("Ambulance Charges", rng.choice([0, 0, rng.randint(800, 3000)]))]
        for j, (lbl, v) in enumerate(rows):
            L.append(f"{['i', 'ii', 'iii', 'v'][j]}. {lbl}: Rs. {f.money(v) if v else '_ _ _ _'}")
        tot = sum(v for _, v in rows)
        L.append(f"                                            {f.lab('Total')} Rs. {f.money(tot)}")
        if rng.random() < 0.3:
            dc = rng.choice([1500, 2000, 3000, 5000])
            L.append("c) Details of Lump sum / cash benefit claimed:")
            L.append(f"i. Hospital Daily Cash: Rs. {f.money(dc)}        Total Rs. {f.money(dc)}")
        L.append("DETAILS OF BILLS ENCLOSED:")
        L.append(f"1.  {f.box('B' + str(rng.randint(1000, 9999)))}   {f.date(dis)}   {hosp}   Hospital Main Bill   {rows[1][1]}")
        L.append(f"DECLARATION BY THE INSURED:  Date: {f.date(dis + timedelta(days=rng.randint(2, 20)))}   Place: {icity.upper()}")
        return rows, tot

    def part_b():
        L.append(f"CLAIM FORM - PART B   TO BE FILLED IN BY THE HOSPITAL      {insurer.upper()}")
        L.append("DETAILS OF HOSPITAL")
        L.append(f"a) {f.lab('Name of the hospital')}: {f.box(hosp)}")
        L.append(f"b) Hospital ID: {f.box('HSP' + str(rng.randint(100000, 999999)))}   c) Type of Hospital: {f.tick(['Network', 'Non Network'], 'Network' if network else 'Non Network')}")
        doc = person(rng, rng.choice(["male", "female"]))
        L.append(f"d) Name of the treating doctor: {f.box(' '.join(x for x in doc[:2]))}   e) Qualification: {rng.choice(['MS', 'MD', 'MS (ORTHO)', 'MD, DM', 'MS (OBG)'])}")
        L.append("DETAILS OF THE PATIENT ADMITTED")
        L.append(f"a) {f.lab('Name of the Patient')}: {f.box(' '.join(x for x in pat[:2]))}")
        L.append(f"b) IP Registration Number: {f.box('IP' + str(rng.randint(10000, 99999)))}   c) {f.lab('Gender')}: {f.tick(['Male', 'Female'], gender.title())}"
                 f"   d) {f.lab('Age')}: Years {f.box(str(age_shown).zfill(2))}")
        L.append(f"f) {f.lab('Date of Admission')}: {f.date(adm)}   h) {f.lab('Date of Discharge')}: {f.date(dis)}")
        L.append(f"j) Type of Admission: {f.tick(['Emergency', 'Planned', 'Day Care', 'Maternity'], 'Maternity' if maternity else rng.choice(['Emergency', 'Planned']))}")
        claimed = rng.randint(15000, 250000)
        L.append(f"m) {f.lab('Total claimed amount')}: {f.money(claimed)}")
        L.append("DETAILS OF AILMENT DIAGNOSED (PRIMARY)")
        L.append(f"i. {f.lab('Primary Diagnosis')}: {icd}  {dx.upper()}")
        for k, (c, ci) in enumerate(comorb):
            L.append(f"{'ii. ' + f.lab('Additional Diagnosis') if k == 0 else 'iii. Co-morbidities'}: {ci}  {c.upper()}")
        if proc:
            L.append(f"i. {f.lab('Procedure 1')}: {pcs}  {proc.upper()}")
        L.append(f"d) Pre-authorization obtained: {f.tick(['Yes', 'No'], 'Yes' if network else 'No')}"
                 + (f"   e) Pre-authorization Number: {f.box('PA' + str(rng.randint(10000000, 99999999)))}" if network else ""))
        L.append(f"g) Hospitalization due to Injury: {f.tick(['Yes', 'No'], 'Yes' if injury else 'No')}")
        if injury:
            L.append(f"i. If Yes, give cause: {f.tick(['Self-inflicted', 'Road Traffic Accident'], 'Road Traffic Accident')}   iv. Reported to Police: Yes [X]"
                     f"   v. FIR no. {f.box(str(rng.randint(100, 999)) + '/2026')}")
        if not network:
            L.append("ADDITIONAL DETAILS IN CASE OF NON NETWORK HOSPITAL")
            L.append(f"a) Address of the Hospital: {f.box(str(rng.randint(1, 200)) + ', HOSPITAL ROAD')}")
            L.append(f"   {f.lab('City')}: {f.box(hcity)}   {f.lab('State')}: {f.box(hstate)}   Pin Code: {f.box(hpin + str(rng.randint(100, 999)))}")
        L.append(f"DECLARATION BY THE HOSPITAL   Date: {f.date(dis)}")
        return claimed

    def part_c():
        L.append("REQUEST FOR CASHLESS HOSPITALISATION FOR HEALTH INSURANCE POLICY - PART C (Revised)")
        L.append(f"Name of the TPA / Insurance Company: {insurer.upper()}")
        L.append(f"Name of the hospital: {hosp.upper()}   Address: {rng.randint(1, 200)}, Main Road, {hcity} - {hpin}{rng.randint(100, 999)}   Rohini ID: {f.box(str(rng.randint(10**12, 10**13 - 1)))}")
        L.append("TO BE FILLED BY INSURED / PATIENT")
        L.append(f"a) Name of the patient: {f.box(' '.join(x for x in pat[:2][::-1]))}")
        L.append(f"b) {f.lab('Gender')}: {f.tick(['Male', 'Female'], gender.title())}   c) {f.lab('Age')}: Years {f.box(str(age_shown).zfill(2))}   d) {f.lab('Date of Birth')}: {f.date(dob)}")
        L.append(f"g) Insured card ID number: {f.box(policy.split('/')[0] + '-' + policy.split('/')[-1] + '-0' + str(rng.randint(1, 4)))}")
        L.append(f"h) Policy number / Name of corporate: {f.box(policy)}")
        if other_ins:
            oi, oc = rng.choice([x for x in INSURERS if x[0] != insurer])
            L.append(f"j) Currently do you have any other mediclaim: Yes [X]  Company name: {oi.upper()}  Give details: {f.box(f'{oc}/IND/2026/{rng.randint(100000, 999999)}')}")
        L.append(f"m) Address of insured patient: {rng.randint(1, 99)}, {rng.choice(['NEHRU NAGAR', 'SECTOR 12', 'MODEL TOWN'])}, {icity.upper()}")
        L.append("TO BE FILLED BY THE TREATING DOCTOR / HOSPITAL")
        L.append(f"f) Provisional diagnosis: {dx.upper()}   i. ICD 10 code: {f.box(icd)}")
        L.append(f"g) Proposed line of treatment: {f.tick(['Medical management', 'Surgical management'], 'Surgical management' if proc else 'Medical management')}")
        if proc:
            L.append(f"h) If surgical, name of surgery: {proc.upper()}   i. ICD 10 PCS code: {f.box(pcs)}")
        L.append(f"a) Date of admission: {f.date(adm)}   c) Emergency / Planned: {f.tick(['Emergency', 'Planned'], rng.choice(['Emergency', 'Planned']))}")
        days = los
        room = rng.choice([1500, 2000, 2500, 3500, 5000])
        rows = [("Per day room rent + nursing & service charges + patient's diet", "room", room),
                ("Expected cost for investigation + diagnostic", "investigation", rng.randint(1500, 15000)),
                ("OT charges", "procedure", rng.randint(5000, 40000) if proc else 0),
                ("Professional fees surgeon + anaesthetist fees + consultation charges", "procedure", rng.randint(5000, 80000)),
                ("Medicines + consumables + cost of implants", "consumables", rng.randint(3000, 90000))]
        L.append(f"d) Expected number of days stay in hospital: {f.box(str(days).zfill(2))} days")
        for k, (lbl, _, v) in zip(["g", "h", "j", "k", "l"], rows):
            L.append(f"{k}) {lbl}: Rs. {f.money(v) if v else 'NIL'}")
        tot = sum(v for _, _, v in rows)
        L.append(f"o) Sum total expected cost of hospitalisation: Rs. {f.money(tot)}")
        L.append(f"DECLARATION   Date: {f.date(adm - timedelta(days=rng.randint(0, 3)))}")
        return rows, tot

    if kind in ("A", "AB"):
        rows, tot = part_a()
        gold["patient"]["name"] = full(pat)
        gold["policy_number"] = policy
        gold["total_amount"] = tot
        gold["line_items"] = [{"description": lbl, "category": "other", "quantity": None, "amount": v} for lbl, v in rows if v]
        if kind == "AB":
            L.append("-" * 90)
            part_b()
    if kind in ("B", "AB"):
        if kind == "B":
            claimed = part_b()
            gold["patient"]["name"] = full(pat[:2])
            gold["total_amount"] = claimed
        gold["diagnoses"] = [{"description": dx, "icd10": icd}] + [{"description": c, "icd10": ci} for c, ci in comorb]
        gold["procedures"] = [proc] if proc else []
        if not network:
            gold["hospital"]["city"] = hcity
    if kind == "C":
        rows, tot = part_c()
        gold["patient"]["name"] = " ".join(pat[:2][::-1]).title()
        gold["policy_number"] = policy
        gold["discharge_date"] = None  # a pre-auth has only the planned admission
        gold["diagnoses"] = [{"description": dx, "icd10": icd}]
        gold["procedures"] = [proc] if proc else []
        gold["hospital"]["city"] = hcity
        gold["total_amount"] = tot
        gold["line_items"] = [{"description": lbl, "category": c, "quantity": None, "amount": v} for lbl, c, v in rows if v]
    doc = "\n".join(L)
    if style == "normalized":
        doc = normalize(doc)
    return {"id": f"form{i:04d}", "kind": kind, "style": style, "hindi": hindi,
            "prompt": doc, "completion": json.dumps(gold, ensure_ascii=False)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=700)
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    rng = random.Random(a.seed)
    rows = [gen_one(rng, i) for i in range(a.n)]
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    with open(a.out, "w", encoding="utf-8") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"wrote {len(rows)} forms -> {a.out}")


if __name__ == "__main__":
    main()
