#!/usr/bin/env python3
"""Hand-written held-out test set (v1, 30 docs). Source of truth for data/test/gold.jsonl.

Written outside Adaption so the benchmark is independent of the training pipeline.
All people, hospitals, insurers, policy and claim numbers are fictional.

  python3 data/test/test_docs.py      -> writes gold.jsonl and REVIEW.md next to this file
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
DOCS = []

# Labels the user has checked by hand (update as review progresses).
REVIEWED = {"t01", "t02", "t03", "t04", "t05", "t06", "t07"}
# Second-pass review by an AI agent (Dec 6): clear errors fixed; judgement calls pending the user.
AGENT_REVIEWED = {f"t{i:02d}" for i in range(8, 61)}


def add(id, lang, doc_type, document, *, name=None, age=None, gender=None, hosp=None, city=None,
        policy=None, claim=None, adm=None, dis=None, dx=(), proc=(), items=(),
        total=None, disc=None, net=None):
    # Conventions (agreed Dec 6): currency always INR; net payable = total on non-claim-form
    # documents with no discount.
    if net is None and total is not None and not disc and doc_type != "claim_form":
        net = total
    DOCS.append({
        "id": id,
        "document": document.strip("\n"),
        "gold": {
            "document_type": doc_type,
            "language": lang,
            "patient": {"name": name, "age": age, "gender": gender},
            "hospital": {"name": hosp, "city": city},
            "policy_number": policy,
            "claim_number": claim,
            "admission_date": adm,
            "discharge_date": dis,
            "diagnoses": [{"description": d, "icd10": c} for d, c in dx],
            "procedures": list(proc),
            "line_items": [{"description": d, "category": c, "quantity": q, "amount": a} for d, c, q, a in items],
            "total_amount": total,
            "discount": disc,
            "net_payable": net,
            "currency": "INR",
        },
    })


# ============================ ENGLISH ============================

add("t01", "en", "hospital_bill", """
NARAYANI HEART & MULTISPECIALITY HOSPITAL
#14, Bannerghatta Road, Bengaluru - 560076        GSTIN: 29AABCN1234F1Z5
                     IP FINAL BILL (CASHLESS)
Bill No : NH/IP/26/08817                     Bill Dt : 18-Oct-2026
UHID    : NH0045521                          IP No   : IP26-3390
Patient : MR. VENKATESH GOWDA                Age/Sex : 61 Y / M
Admitted: 14-Oct-2026 09:40                  Discharged: 18-Oct-2026 11:15
Consultant: Dr. A. Raghunath (Cardiology)
Payer   : Suraksha General Insurance Co. Ltd.
Policy No: SGI/HL/2026/0045571               Claim Ref: CL-26-118290
Diagnosis: Acute anterior wall STEMI (I21.0); Type 2 DM (E11.9)
Procedure: PTCA with DES to LAD
--------------------------------------------------------------------
Particulars                              Qty        Amount (Rs)
--------------------------------------------------------------------
Room Rent - Twin Sharing                  4          18,000.00
ICCU Charges                              1           9,500.00
Cath Lab / PTCA Procedure                 1        1,35,000.00
Drug Eluting Stent                        1          38,500.00
Pharmacy & Medicines                                 22,340.50
Investigations (ECG, Echo, Trop-I, Lipid)            11,200.00
Consultant Visits                         6           7,200.00
--------------------------------------------------------------------
Gross Total                                        2,41,740.50
Less: Discount (Corporate)                            5,000.00
Net Amount                                         2,36,740.50
This is a computer generated bill.
""", name="Venkatesh Gowda", age=61, gender="male",
    hosp="Narayani Heart & Multispeciality Hospital", city="Bengaluru",
    policy="SGI/HL/2026/0045571", claim="CL-26-118290", adm="2026-10-14", dis="2026-10-18",
    dx=[("Acute anterior wall ST-elevation myocardial infarction", "I21.0"), ("Type 2 diabetes mellitus", "E11.9")],
    proc=["PTCA with drug-eluting stent to LAD"],
    items=[("Room Rent - Twin Sharing", "room", 4, 18000), ("ICCU Charges", "room", 1, 9500),
           ("Cath Lab / PTCA Procedure", "procedure", 1, 135000), ("Drug Eluting Stent", "consumables", 1, 38500),
           ("Pharmacy & Medicines", "pharmacy", None, 22340.5),
           ("Investigations (ECG, Echo, Trop-I, Lipid)", "investigation", None, 11200),
           ("Consultant Visits", "consultation", 6, 7200)],
    total=241740.5, disc=5000, net=236740.5)

add("t02", "en", "discharge_summary", """
MEENAKSHI EYE CARE CENTRE
Anna Nagar, Madurai - 625020
DISCHARGE SUMMARY - DAY CARE

Name : Smt. Kamala Subramanian          Age : 68 yrs     Sex : F
MRD No : MEC/26/7781
DOA : 02.09.2026                        DOD : 02.09.2026

Diagnosis : Age related (senile) cataract, right eye - H25.9
Surgery   : Phacoemulsification with foldable IOL implantation (RE)
            under topical anaesthesia.  Surgeon: Dr. R. Prabhu
Post-op   : Uneventful. VA at discharge 6/18 (RE).

Advice:
 1. Moxifloxacin + Prednisolone eye drops 6 times/day x 1 week
 2. Do not rub the eye. Wear dark glasses outdoors.
 3. Review after 1 week or SOS if pain / redness.
""", name="Kamala Subramanian", age=68, gender="female", hosp="Meenakshi Eye Care Centre", city="Madurai",
    adm="2026-09-02", dis="2026-09-02",
    dx=[("Age-related cataract, right eye", "H25.9")],
    proc=["Phacoemulsification with foldable IOL implantation, right eye"])

add("t03", "en", "pharmacy_bill", """
AROGYA MEDICAL STORES
12B, Gariahat Road, Kolkata-700019     D.L. No. WB/KOL/20B-4411
CASH MEMO                 No. 004417          Date 11/11/2026
Patient: Anirban Ghoshal                 Dr. S. Mitra
Sl  Product                       Batch  Exp    Qty   MRP      Amount
1   Tab Metformin 500mg           M2231  08/27  30    2.10      63.00
2   Tab Glimepiride 1mg           GL098  04/28  30    4.50     135.00
3   Cap Pantoprazole 40mg         PZ771  01/28  15    8.20     123.00
4   Insulin Glargine 100IU/ml pen IG55   06/27  1   845.00     845.00
5   Glucometer strips (50)        ST02   12/27  1   899.00     899.00
                                               Total        2065.00
                                               Disc 10%      206.50
                                               Net Amt      1858.50
Rs. One Thousand Eight Hundred Fifty Eight and Paise Fifty Only
Goods once sold will not be taken back.
""", name="Anirban Ghoshal", hosp="Arogya Medical Stores", city="Kolkata",
    items=[("Tab Metformin 500mg", "pharmacy", 30, 63), ("Tab Glimepiride 1mg", "pharmacy", 30, 135),
           ("Cap Pantoprazole 40mg", "pharmacy", 15, 123), ("Insulin Glargine 100IU/ml pen", "pharmacy", 1, 845),
           ("Glucometer strips (50)", "consumables", 1, 899)],
    total=2065, disc=206.5, net=1858.5)

add("t04", "en", "claim_form", """
SURAKSHA GENERAL INSURANCE CO. LTD.
CLAIM FORM - PART B  (TO BE FILLED IN BY THE HOSPITAL)
1. Name of Hospital : Deccan Ortho & Trauma Centre      City : Hyderabad
2. Name of Patient  : Mohammed Zubair Qadri    Age : 34    Gender : Male
3. Policy No.       : SGI-IND-77120934
   Claim/Intimation No. : INT/2026/0091127
4. Date of Admission : 21/08/2026     Date of Discharge : 26/08/2026
5. Nature of illness / injury : Closed fracture shaft of right femur
   following road traffic accident.      ICD-10 : S72.3
6. Procedure : Closed reduction and internal fixation with
   intramedullary nailing (CRIF - IM nail), right femur
7. Details of claim (Rs.)
   a) Room, boarding & nursing ............ 14,500
   b) Surgeon / Anaesthetist fees ......... 35,000
   c) OT charges .......................... 12,000
   d) Implants (IM nail) .................. 28,600
   e) Medicines & consumables ............. 9,870
   f) Investigations (X-ray, CT) .......... 6,250
   Total amount claimed .................. 1,06,220
Signature & seal of hospital authority: ____________
""", name="Mohammed Zubair Qadri", age=34, gender="male", hosp="Deccan Ortho & Trauma Centre", city="Hyderabad",
    policy="SGI-IND-77120934", claim="INT/2026/0091127", adm="2026-08-21", dis="2026-08-26",
    dx=[("Closed fracture of shaft of right femur following road traffic accident", "S72.3")],
    proc=["Closed reduction and internal fixation with intramedullary nailing, right femur"],
    items=[("Room, boarding & nursing", "room", None, 14500), ("Surgeon / Anaesthetist fees", "procedure", None, 35000),
           ("OT charges", "procedure", None, 12000), ("Implants (IM nail)", "consumables", None, 28600),
           ("Medicines & consumables", "pharmacy", None, 9870), ("Investigations (X-ray, CT)", "investigation", None, 6250)],
    total=106220)

add("t05", "en", "lab_report", """
AVADH DIAGNOSTICS & PATHOLOGY
Hazratganj, Lucknow                     NABL Accredited Lab
Patient : Ms. Ananya Srivastava        Age/Gender : 27 Y / F
Ref. By : Dr. K. Tandon                Lab ID : AD-261106-044
Collected : 06-Nov-2026 08:12          Reported : 06-Nov-2026 14:40

COMPLETE BLOOD COUNT
Haemoglobin           10.2   g/dL      (12.0 - 15.0)   L
Total Leucocyte Count 3,200  /cumm     (4,000 - 11,000) L
Platelet Count        82,000 /cumm     (1,50,000 - 4,10,000) L
Haematocrit           31.4   %         (36 - 46)

DENGUE NS1 ANTIGEN (ELISA) : POSITIVE

Impression: Findings suggestive of dengue fever with thrombocytopenia.
Kindly correlate clinically.            -- End of Report --
""", name="Ananya Srivastava", age=27, gender="female", hosp="Avadh Diagnostics & Pathology", city="Lucknow",
    dx=[("Dengue fever with thrombocytopenia", None)])

add("t06", "en", "hospital_bill", """
SHlV SHAKTl NURSlNG H0ME
Kankarbagh, Patna - 800020          Ph: 0612-235l987
FlNAL BlLL                          Bill No. 2611/O48
Name of Patient : Sri Ramesh Prasad Yadav     Age 45 Yr    Sex M
D.O.A. 9/10/2026         D.O.D. 13/10/2026
Diagnosis : Enteric fever (Typhoid)
-------------------------------------------------
Bed charge 4 days @ 1000/-               4000/-
Doctor visit                             2000/-
Medicine (as per bill attached)          3650/-
Pathology (Widal, CBC, LFT)              1450/-
Nursing / Misc                            800/-
-------------------------------------------------
Total                                   11900/-
Rs. Eleven thousand nine hundred only
                                      PAID - Cash
""", name="Ramesh Prasad Yadav", age=45, gender="male", hosp="Shiv Shakti Nursing Home", city="Patna",
    adm="2026-10-09", dis="2026-10-13",
    dx=[("Enteric fever (typhoid)", None)],
    items=[("Bed charge", "room", 4, 4000), ("Doctor visit", "consultation", None, 2000),
           ("Medicine", "pharmacy", None, 3650), ("Pathology (Widal, CBC, LFT)", "investigation", None, 1450),
           ("Nursing / Misc", "other", None, 800)],
    total=11900)

add("t07", "en", "discharge_summary", """
SHEKHAWATI WOMEN & CHILD HOSPITAL
Malviya Nagar, Jaipur
DISCHARGE SUMMARY
Patient : Mrs. Ritika Pandey  W/o Mr. Saurabh Pandey     Age : 29    Sex : F
IPD No. : 26/4410               Policy No. : ASH/26/5562019
DOA : 17/07/2026                DOD : 21/07/2026
Final Diagnosis : G2P1L1, term pregnancy with previous LSCS - delivered by
                  elective repeat LSCS (O82)
Procedure : Elective lower segment caesarean section under spinal
            anaesthesia on 18/07/2026. Baby: male, 3.1 kg, cried at birth.
Course : Post-op period uneventful. Sutures healthy.
Advice : Tab Iron + Calcium x 3 months. Suture removal on day 7.
         Exclusive breastfeeding. Review in OPD after 1 week.
""", name="Ritika Pandey", age=29, gender="female", hosp="Shekhawati Women & Child Hospital", city="Jaipur",
    policy="ASH/26/5562019", adm="2026-07-17", dis="2026-07-21",
    dx=[("Term pregnancy with previous caesarean section, delivered by elective repeat LSCS", "O82")],
    proc=["Elective lower segment caesarean section"])

add("t08", "en", "hospital_bill", """
SABARMATI UROLOGY HOSPITAL PVT LTD
Navrangpura, Ahmedabad
FINAL BILL - PACKAGE
Pt : Hitesh Vaghela     42/M          Reg : 26-0991
Adm : 03/03/2026     Dis : 05/03/2026
Dx  : Right lower ureteric calculus 9mm (N20.1)
Procedure : URSL with DJ stenting (RT)
Description                                                    Amount
Package - URSL (incl. room 2 days, OT, surgeon, anaesthesia)   55,000.00
DJ Stent                                                        4,200.00
Extra Medicines (outside package)                               1,865.00
CT KUB (pre-op)                                                 3,500.00
Gross Amount                                                   64,565.00
Authorised Signatory
""", name="Hitesh Vaghela", age=42, gender="male", hosp="Sabarmati Urology Hospital Pvt Ltd", city="Ahmedabad",
    adm="2026-03-03", dis="2026-03-05",
    dx=[("Right lower ureteric calculus", "N20.1")],
    proc=["Ureteroscopic lithotripsy (URSL) with DJ stenting, right"],
    items=[("Package - URSL (incl. room 2 days, OT, surgeon, anaesthesia)", "procedure", None, 55000), ("DJ Stent", "consumables", None, 4200),
           ("Extra Medicines (outside package)", "pharmacy", None, 1865), ("CT KUB (pre-op)", "investigation", None, 3500)],
    total=64565)

add("t09", "en", "claim_form", """
HEALTHLINE TPA SERVICES PVT. LTD.
REQUEST FOR CASHLESS HOSPITALISATION (PRE-AUTHORISATION)
Insurer : Bharat Raksha Health Insurance
Hospital : Yamuna Vihar Multispeciality Hospital, Delhi
Patient Name : Tanvi Mehrotra            Age : 22      Sex : F
Policy No : BRH/FAM/2026/883104      Member ID : BRH-883104-03
Date of admission : 29/11/2026
Provisional diagnosis : Dengue fever (A90) with thrombocytopenia
Proposed line of treatment : Medical management
Estimated cost of hospitalisation :
   Room rent per day 3,000 x 4 days ............. 12,000
   Medicines .................................... 8,000
   Investigations ............................... 6,500
   Consultation ................................. 4,000
   Total estimated cost ......................... 30,500
Treating doctor : Dr. V. Malhotra (MD)
""", name="Tanvi Mehrotra", age=22, gender="female", hosp="Yamuna Vihar Multispeciality Hospital", city="Delhi",
    policy="BRH/FAM/2026/883104", adm="2026-11-29",
    dx=[("Dengue fever with thrombocytopenia", "A90")],
    items=[("Room rent", "room", 4, 12000), ("Medicines", "pharmacy", None, 8000),
           ("Investigations", "investigation", None, 6500), ("Consultation", "consultation", None, 4000)],
    total=30500)

add("t10", "en", "pharmacy_bill", """
SRI VENKATESWARA PHARMACY
T. Nagar, Chennai - 600017
Bill No: SVP/9921                           Dt: 14.08.2026
Name: V. Kanagavalli        Age: 74             Rx: Dr. Balaji (Cardio)
Item                         Qty        Amount
Tab Ecosprin 75               30        Rs 54.00
Tab Atorva 20                 30        Rs 312.00
Tab Metoprolol XL 25          30        Rs 198.60
Tab Clopidogrel 75            30        Rs 285.00
                         Total          Rs 849.60
Get well soon
""", name="V. Kanagavalli", age=74, hosp="Sri Venkateswara Pharmacy", city="Chennai",
    items=[("Tab Ecosprin 75", "pharmacy", 30, 54), ("Tab Atorva 20", "pharmacy", 30, 312),
           ("Tab Metoprolol XL 25", "pharmacy", 30, 198.6), ("Tab Clopidogrel 75", "pharmacy", 30, 285)],
    total=849.6)

add("t11", "en", "discharge_summary", """
PERIYAR MEDICAL MISSION HOSPITAL, KOCHI
Department of Pulmonary Medicine - DISCHARGE SUMMARY
Name : Jacob Puthenpurackal          Age/Sex : 79/M          IP No : PMM-26-11873
Admitted on : 01 Nov 2026       Discharged on : 08 Nov 2026
Diagnosis :
  1. Community acquired pneumonia, right lower lobe
  2. Type 2 respiratory failure - resolved
  3. K/c/o COPD
Course in hospital : Admitted with fever, cough and breathlessness. CXR -
  RLL consolidation. Treated with IV antibiotics and NIV support for 2 days.
  Gradually improved, weaned to room air.
Condition at discharge : Stable.
Advice : Tab Amoxiclav 625 BD x 5 days, inhalers as before, review after 1 week.
""", name="Jacob Puthenpurackal", age=79, gender="male", hosp="Periyar Medical Mission Hospital", city="Kochi",
    adm="2026-11-01", dis="2026-11-08",
    dx=[("Community acquired pneumonia, right lower lobe", None), ("Type 2 respiratory failure", None),
        ("Chronic obstructive pulmonary disease", None)])

add("t12", "en", "hospital_bill", """
UPPER LAKE CHILDREN'S HOSPITAL
Kolar Road, Bhopal              DAY CARE BILL        Bill No: ULC/DC/1458
Patient : Zoya Siddiqui     Age : 8 yrs    Sex : F     Guardian : Arif Siddiqui
Date of admission & discharge : 22-06-2026
Dx : Acute gastroenteritis with mild dehydration
  IV fluids & cannulation ............. 1,200
  Emergency consultation .............. 800
  Medicines ........................... 640
  Stool R/M, CBC ...................... 550
  Total ............................... 3,190
  Discount (staff ward) ............... 190
  Net payable ......................... 3,000
Received with thanks.
""", name="Zoya Siddiqui", age=8, gender="female", hosp="Upper Lake Children's Hospital", city="Bhopal",
    adm="2026-06-22", dis="2026-06-22",
    dx=[("Acute gastroenteritis with mild dehydration", None)],
    items=[("IV fluids & cannulation", "procedure", None, 1200), ("Emergency consultation", "consultation", None, 800),
           ("Medicines", "pharmacy", None, 640), ("Stool R/M, CBC", "investigation", None, 550)],
    total=3190, disc=190, net=3000)

add("t13", "en", "lab_report", """
SURYA PATH LAB
Adajan, Surat                        RECEIPT CUM REPORT      Lab No: 88213
Patient: Kiran Desai       Sex/Age: M / 51 Y      Date: 19/09/2026
Ref: Self
MALARIA PARASITE - Rapid card (Pf/Pv Ag) : P. falciparum DETECTED
PERIPHERAL SMEAR : Ring forms of P. falciparum seen
CBC : Hb 11.8, TLC 6,400, Platelets 1,12,000
Impression : Plasmodium falciparum malaria
Charges : Malaria Ag card 450 | Peripheral smear 150 | CBC 300 | Total 900 (paid)
""", name="Kiran Desai", age=51, gender="male", hosp="Surya Path Lab", city="Surat",
    dx=[("Plasmodium falciparum malaria", None)],
    items=[("Malaria Ag card", "investigation", None, 450), ("Peripheral smear", "investigation", None, 150),
           ("CBC", "investigation", None, 300)],
    total=900)

add("t14", "en", "other", """
Dr. Sameer Deshpande  MD (Medicine)
ORANGE CITY CLINIC, Dharampeth, Nagpur      Reg. No. MMC-2011/04/1187
OPD Slip / Receipt No. 3391                   Date: 30-Oct-26
Name: Vaishali Kale        Age: 38      Sex: F
C/o fever x 3 days, body ache, headache
O/E: Temp 100.8 F, PR 96/min, BP 118/76
Dx: Viral fever
Rx:  1. Tab PCM 650  TDS x 3 days
     2. Tab Cetirizine 10  HS x 3 days
     3. Plenty of oral fluids
Consultation fee Rs. 600/- received.
""", name="Vaishali Kale", age=38, gender="female", hosp="Orange City Clinic", city="Nagpur",
    dx=[("Viral fever", None)],
    items=[("Consultation fee", "consultation", None, 600)], total=600)

add("t15", "en", "discharge_summary", """
BRAHMAPUTRA HOSPITAL & RESEARCH CENTRE, GUWAHATI
DISCHARGE SUMMARY - DEPT. OF GENERAL SURGERY
Name: Bikash Saikia      Age/Sex: 19/M      Reg No: BH/26/30914
Policy No: NEI/26/HL/77310 (Group Mediclaim)       Claim No: GM-2026-55102
DOA: 12/10/2026     DOD: 15/10/2026
Diagnosis: Acute appendicitis (K35.80)
Surgery: Laparoscopic appendicectomy done on 12/10/2026 under GA.
Histopathology: Acute suppurative appendicitis.
Advice: Tab Cefuroxime 500 BD x 5 days, no heavy lifting for 4 weeks,
        suture removal after 7 days.
""", name="Bikash Saikia", age=19, gender="male", hosp="Brahmaputra Hospital & Research Centre", city="Guwahati",
    policy="NEI/26/HL/77310", claim="GM-2026-55102", adm="2026-10-12", dis="2026-10-15",
    dx=[("Acute appendicitis", "K35.80")], proc=["Laparoscopic appendicectomy"])

# ============================ HINDI ============================

add("t16", "hi", "hospital_bill", """
गंगा सेवा अस्पताल
लंका, वाराणसी (उ.प्र.)
                        अंतिम बिल
बिल सं.: GSA/2026/1187                      दिनांक: 16/09/2026
रोगी का नाम: रामकिशोर मिश्रा      आयु: 47 वर्ष      लिंग: पुरुष
भर्ती तिथि: 12/09/2026             छुट्टी तिथि: 16/09/2026
निदान: मलेरिया (P. vivax)
-----------------------------------------------------
विवरण                                    राशि (₹)
कमरा किराया (4 दिन × 1500)                  6,000
डॉक्टर परामर्श                               2,400
दवाइयाँ                                      4,780
जाँच (MP card, CBC, LFT)                    1,620
-----------------------------------------------------
कुल राशि                                    14,800
छूट                                             800
देय राशि                                    14,000
भुगतान: नकद                                  [PAID]
""", name="रामकिशोर मिश्रा", age=47, gender="male", hosp="गंगा सेवा अस्पताल", city="वाराणसी",
    adm="2026-09-12", dis="2026-09-16",
    dx=[("Malaria (Plasmodium vivax)", None)],
    items=[("कमरा किराया", "room", 4, 6000), ("डॉक्टर परामर्श", "consultation", None, 2400),
           ("दवाइयाँ", "pharmacy", None, 4780), ("जाँच (MP card, CBC, LFT)", "investigation", None, 1620)],
    total=14800, disc=800, net=14000)

add("t17", "hi", "discharge_summary", """
मालवा मल्टीस्पेशलिटी हॉस्पिटल, इंदौर
डिस्चार्ज सारांश
नाम: श्रीमती सरला जैन          उम्र: 63 वर्ष          लिंग: महिला
आईपी नं.: MMH/IP/26/2290
भर्ती: 3 नवंबर 2026              डिस्चार्ज: 9 नवंबर 2026
अंतिम निदान:
  1. बाएँ पैर का डायबिटिक फुट अल्सर (संक्रमित)
  2. टाइप 2 डायबिटीज़ मेलिटस (अनियंत्रित)
ऑपरेशन: 4 नवंबर 2026 को बाएँ पैर के अल्सर का सर्जिकल डिब्राइडमेंट (Surgical debridement)
उपचार: IV antibiotics, इंसुलिन से शुगर नियंत्रण, रोज़ ड्रेसिंग।
छुट्टी के समय स्थिति: घाव साफ़, शुगर नियंत्रित।
सलाह: रोज़ ड्रेसिंग करवाएँ, दिन में दो बार शुगर जाँचें, 1 हफ्ते बाद OPD में दिखाएँ।
""", name="सरला जैन", age=63, gender="female", hosp="मालवा मल्टीस्पेशलिटी हॉस्पिटल", city="इंदौर",
    adm="2026-11-03", dis="2026-11-09",
    dx=[("Infected diabetic foot ulcer, left foot", None), ("Uncontrolled type 2 diabetes mellitus", None)],
    proc=["Surgical debridement of left foot ulcer"])

add("t18", "hi", "pharmacy_bill", """
जय माँ तारा मेडिकल हॉल
अशोक राजपथ, पटना
कैश मेमो            क्र. ४५१२             दिनांक: ०२/१२/२०२६
रोगी: बैजनाथ चौरसिया
दवा का नाम                   मात्रा        राशि
Azithromycin 500 टैबलेट         ३        १२०.००
Paracetamol 650 टैबलेट         १०         ३०.००
ORS पैकेट                       ५        १००.००
Cetirizine 10 टैबलेट            १०         २५.००
                           कुल            २७५.००
धन्यवाद, फिर पधारें।
""", name="बैजनाथ चौरसिया", hosp="जय माँ तारा मेडिकल हॉल", city="पटना",
    items=[("Azithromycin 500 टैबलेट", "pharmacy", 3, 120), ("Paracetamol 650 टैबलेट", "pharmacy", 10, 30),
           ("ORS पैकेट", "pharmacy", 5, 100), ("Cetirizine 10 टैबलेट", "pharmacy", 10, 25)],
    total=275)

add("t19", "hi", "claim_form", """
भारत रक्षा हेल्थ इंश्योरेंस
दावा प्रपत्र (क्लेम फॉर्म) – भाग ख (अस्पताल द्वारा भरा जाए)
अस्पताल का नाम: छत्तीसगढ़ ऑर्थो केयर          शहर: रायपुर
रोगी का नाम: दिनेश साहू        आयु: 52        लिंग: पुरुष
पॉलिसी संख्या: BRH/IND/2026/440918
दावा संख्या: CLM-RPR-260778
भर्ती की तिथि: 05.10.2026          डिस्चार्ज की तिथि: 10.10.2026
रोग/चोट का विवरण: दाएँ पैर की टिबिया हड्डी का बंद फ्रैक्चर (गिरने से)     ICD-10: S82.2
प्रक्रिया: ORIF with plating (ओपन रिडक्शन एवं इंटरनल फिक्सेशन)
दावे का विवरण (₹):
  कमरा व नर्सिंग ........................ 10,000
  सर्जन व एनेस्थीसिया शुल्क ............. 25,000
  ओटी शुल्क ............................. 8,000
  इम्प्लांट (प्लेट व स्क्रू) ............... 18,500
  दवाइयाँ ................................ 7,300
  एक्स-रे व जाँच .......................... 3,200
  कुल दावा राशि ......................... 72,000
अस्पताल की मुहर व हस्ताक्षर
""", name="दिनेश साहू", age=52, gender="male", hosp="छत्तीसगढ़ ऑर्थो केयर", city="रायपुर",
    policy="BRH/IND/2026/440918", claim="CLM-RPR-260778", adm="2026-10-05", dis="2026-10-10",
    dx=[("Closed fracture of right tibia due to fall", "S82.2")],
    proc=["Open reduction and internal fixation (ORIF) with plating"],
    items=[("कमरा व नर्सिंग", "room", None, 10000), ("सर्जन व एनेस्थीसिया शुल्क", "procedure", None, 25000),
           ("ओटी शुल्क", "procedure", None, 8000), ("इम्प्लांट (प्लेट व स्क्रू)", "consumables", None, 18500),
           ("दवाइयाँ", "pharmacy", None, 7300), ("एक्स-रे व जाँच", "investigation", None, 3200)],
    total=72000)

add("t20", "hi", "lab_report", """
ताज पैथोलॉजी लैब
फतेहाबाद रोड, आगरा
रोगी: कु. प्रिया चौहान       उम्र: 16 वर्ष       लिंग: स्त्री
नमूना तिथि: 25/11/2026                  रेफ़र: डॉ. एस. के. गोयल
जाँच: विडाल टेस्ट (Widal - slide method)
   S. Typhi O  : 1:160
   S. Typhi H  : 1:320
   S. Paratyphi AH : 1:40
परिणाम: पॉज़िटिव — टाइफाइड बुखार की संभावना। चिकित्सकीय सहसंबंध आवश्यक।
शुल्क: Widal ₹250, CBC ₹300, कुल ₹550
""", name="प्रिया चौहान", age=16, gender="female", hosp="ताज पैथोलॉजी लैब", city="आगरा",
    dx=[("Probable typhoid fever", None)],
    items=[("Widal", "investigation", None, 250), ("CBC", "investigation", None, 300)],
    total=550)

add("t21", "hi", "discharge_summary", """
दून सेवा चिकित्सालय, देहरादून
छुट्टी पर्ची / डिस्चार्ज सारांश
नाम: महेश नेगी         उम्र: 70 वर्ष         लिंग: पुरुष
भर्ती: 18-11-2026          छुट्टी: 24-11-2026
निदान: वायरल निमोनिया, हाइपोक्सिया के साथ
उपचार: ऑक्सीजन थेरेपी, नेबुलाइज़ेशन, IV fluids व एंटीबायोटिक।
SpO2 भर्ती के समय 86% थी, छुट्टी के समय 95% (room air)।
सलाह: भाप लें, गर्म पानी पिएँ, 5 दिन बाद दिखाएँ। साँस फूलने पर तुरंत आएँ।
""", name="महेश नेगी", age=70, gender="male", hosp="दून सेवा चिकित्सालय", city="देहरादून",
    adm="2026-11-18", dis="2026-11-24",
    dx=[("Viral pneumonia with hypoxia", None)])

add("t22", "hi", "hospital_bill", """
राप्ती मातृ एवं शिशु चिकित्सालय, गोरखपुर
बिल सं. RMS/889                                दिनांक: 12/11/2026
मरीज़: श्रीमती अनीता यादव      उम्र: 26      लिंग: महिला
भर्ती: 08/11/2026          छुट्टी: 12/11/2026
निदान: प्रसव के दौरान भ्रूण संकट (Fetal distress)
ऑपरेशन: आपातकालीन सिजेरियन (Emergency LSCS) – 08/11/2026
विवरण                                   राशि
ऑपरेशन पैकेज (LSCS)                    35,000
कमरा किराया 4 दिन                        6,000
दवाइयाँ व सामग्री                         5,450
नवजात शिशु देखभाल                       2,500
कुल                                    48,950
छूट                                      1,950
देय राशि                                47,000
""", name="अनीता यादव", age=26, gender="female", hosp="राप्ती मातृ एवं शिशु चिकित्सालय", city="गोरखपुर",
    adm="2026-11-08", dis="2026-11-12",
    dx=[("Fetal distress during labour", None)],
    proc=["Emergency lower segment caesarean section"],
    items=[("ऑपरेशन पैकेज (LSCS)", "procedure", None, 35000), ("कमरा किराया", "room", 4, 6000),
           ("दवाइयाँ व सामग्री", "pharmacy", None, 5450), ("नवजात शिशु देखभाल", "other", None, 2500)],
    total=48950, disc=1950, net=47000)

add("t23", "mixed", "discharge_summary", """
RANCHI HEART CENTRE / राँची हार्ट सेंटर
Bariatu Road, Ranchi
DISCHARGE SUMMARY / डिस्चार्ज सारांश
Patient / रोगी : Mr. Shyam Sundar Mahto / श्याम सुंदर महतो     Age / उम्र : 56     Sex : M
Admission / भर्ती : 07-Sep-2026          Discharge / छुट्टी : 09-Sep-2026
Diagnosis / निदान : 1. Unstable angina (I20.0)   2. Hypertension (I10)
Procedure : Coronary angiography (CAG) via right radial route on 08-Sep-2026 -
            double vessel disease, advised elective PTCA.
सलाह (Advice):
  - Tab Ecosprin 75, Tab Atorva 40, Tab Metoprolol 25 रोज़ लें।
  - सीने में दर्द होने पर तुरंत इमरजेंसी आएँ।
  - 2 हफ्ते बाद PTCA के लिए दिखाएँ।
""", name="Shyam Sundar Mahto", age=56, gender="male", hosp="Ranchi Heart Centre", city="Ranchi",
    adm="2026-09-07", dis="2026-09-09",
    dx=[("Unstable angina", "I20.0"), ("Hypertension", "I10")],
    proc=["Coronary angiography via right radial route"])

# ============================ HINGLISH ============================

add("t24", "hinglish", "hospital_bill", """
GURU KIRPA HOSPITAL
Model Town, Ludhiana
Final Bill no. GKH-2214                         Date 28/10/2026
Patient: Harleen Kaur Sandhu, 41 saal, Female
Bharti: 26/10/2026          Chutti: 28/10/2026
Bimari: Acute gastroenteritis, dehydration ke saath
Kharche ki details:
  Kamra (2 din x 1800) ................. 3,600
  Doctor fees .......................... 1,500
  Dawaiyan / IV drip ................... 2,950
  Test (CBC, KFT, stool) ............... 1,100
  Kul rakam ............................ 9,150
Note: Mareez ko 2 din se ulti aur dast the, ab haalat theek hai.
Bill ka bhugtan cash mein ho gaya hai.
""", name="Harleen Kaur Sandhu", age=41, gender="female", hosp="Guru Kirpa Hospital", city="Ludhiana",
    adm="2026-10-26", dis="2026-10-28",
    dx=[("Acute gastroenteritis with dehydration", None)],
    items=[("Kamra", "room", 2, 3600), ("Doctor fees", "consultation", None, 1500),
           ("Dawaiyan / IV drip", "pharmacy", None, 2950), ("Test (CBC, KFT, stool)", "investigation", None, 1100)],
    total=9150)

add("t25", "hinglish", "discharge_summary", """
KRISHNA LIFE HOSPITAL, MEERUT
Discharge Summary
Naam: Rohit Tyagi        Umar: 24        Ling: Purush
Policy No: BRH/IND/2026/551207
Admit kiya: 02-11-2026            Discharge: 06-11-2026
Diagnosis: Dengue fever with thrombocytopenia (platelets 38,000)
Mareez ko 5 din se tez bukhar aur body pain tha. NS1 positive aaya.
Platelet count kam hone ki wajah se admit kiya gaya. IV fluids diye gaye,
platelets 1,10,000 pe aane ke baad chutti di gayi.
Salah: Paani zyada piyein, 3 din baad CBC repeat karayein. Bukhar dobara
aaye ya bleeding ho to turant aayein.
""", name="Rohit Tyagi", age=24, gender="male", hosp="Krishna Life Hospital", city="Meerut",
    policy="BRH/IND/2026/551207", adm="2026-11-02", dis="2026-11-06",
    dx=[("Dengue fever with thrombocytopenia", None)])

add("t26", "hinglish", "pharmacy_bill", """
SHUKLA MEDICAL AGENCY
Swaroop Nagar, Kanpur
Bill no 7781                                Dinank: 15/11/2026
Mareez: Kamlesh Shukla (age 66)
Dawai ka naam              Qty        Rakam
Tab Amlodipine 5mg          30        96.00
Tab Telmisartan 40          30       210.00
Syp Lactulose 200ml          1       185.00
                         Total       491.00
Note: Dawai khana khane ke baad lena hai. Ek mahine ka stock hai.
""", name="Kamlesh Shukla", age=66, hosp="Shukla Medical Agency", city="Kanpur",
    items=[("Tab Amlodipine 5mg", "pharmacy", 30, 96), ("Tab Telmisartan 40", "pharmacy", 30, 210),
           ("Syp Lactulose 200ml", "pharmacy", 1, 185)],
    total=491)

add("t27", "hinglish", "claim_form", """
SURAKSHA GENERAL INSURANCE - REIMBURSEMENT CLAIM FORM
Hospital: Amrit Netralaya, Amritsar
Patient: Gurdial Singh Bajwa, umar 71, male
Policy No: SGI/SR/2026/310045            Claim No: RMB-26-0094451
Bharti / Operation date: 19/09/2026      Chutti: 19/09/2026 (day care)
Bimari: Mature cataract, left eye        ICD: H25.9
Operation: Phaco with IOL, left eye
Claim details:
  Surgery package ...................... 28,000
  Lens (IOL) ........................... 12,000
  Dawaiyan ............................. 1,450
  Pre-op test .......................... 950
  Total claim .......................... 42,400
Ghoshna: Main ghoshna karta hoon ki upar di gayi jaankari sahi hai.
Original bills saath mein lagaye hain.
""", name="Gurdial Singh Bajwa", age=71, gender="male", hosp="Amrit Netralaya", city="Amritsar",
    policy="SGI/SR/2026/310045", claim="RMB-26-0094451", adm="2026-09-19", dis="2026-09-19",
    dx=[("Mature cataract, left eye", "H25.9")], proc=["Phacoemulsification with IOL, left eye"],
    items=[("Surgery package", "procedure", None, 28000), ("Lens (IOL)", "consumables", None, 12000),
           ("Dawaiyan", "pharmacy", None, 1450), ("Pre-op test", "investigation", None, 950)],
    total=42400)

add("t28", "hinglish", "lab_report", """
PINNACLE DIAGNOSTICS
Sector 18, Noida
Patient: Shalini Arora          F / 35          Sample date: 12/11/2026
THYROID PROFILE
  TSH        9.8   uIU/mL    (0.4 - 4.5)    HIGH
  Free T4    0.7   ng/dL     (0.8 - 1.8)    LOW
Remarks: Report ke hisaab se hypothyroidism ki sambhavna hai. Doctor se
consult karein. Agla test 6 hafte baad karayein.
Charges: Thyroid profile Rs 650 (paid online)
""", name="Shalini Arora", age=35, gender="female", hosp="Pinnacle Diagnostics", city="Noida",
    dx=[("Probable hypothyroidism", None)],
    items=[("Thyroid profile", "investigation", None, 650)], total=650)

add("t29", "hinglish", "hospital_bill", """
MARUDHAR KIDNEY HOSPITAL
Paota, Jodhpur
Bill no MKH/26/3310
Patient: Prakash Choudhary       38 / M
Bharti: 14.10.2026         Chutti: 18.10.2026
Diagnosis: Left renal calculus 22 mm (N20.0)
Operation: PCNL (left)
  Package PCNL .............................. 65,000
  Room upgrade difference (2 din) ........... 4,000
  Extra dawaiyan ............................ 3,280
  Total ..................................... 72,280
  Discount .................................. 2,280
  Net payable ............................... 70,000
Note: Mareez ko 2 hafte baad DJ stent nikalne ke liye aana hai.
""", name="Prakash Choudhary", age=38, gender="male", hosp="Marudhar Kidney Hospital", city="Jodhpur",
    adm="2026-10-14", dis="2026-10-18",
    dx=[("Left renal calculus", "N20.0")], proc=["Percutaneous nephrolithotomy (PCNL), left"],
    items=[("Package PCNL", "procedure", None, 65000), ("Room upgrade difference", "room", 2, 4000),
           ("Extra dawaiyan", "pharmacy", None, 3280)],
    total=72280, disc=2280, net=70000)

add("t30", "hinglish", "other", """
DR. NILESH JOSHI CLINIC
Dadar (W), Mumbai
OPD Date: 01/12/2026
Patient: Sanjay Kadam       Age 49       M
C/o: Sar dard aur chakkar 1 hafte se
BP: 170/100 mmHg
Dx: Hypertension (newly diagnosed)
Rx: Tab Amlodipine 5mg OD
Salah: Namak kam khayein, roz 30 min walk karein, 2 hafte baad BP check karayein.
Fees: Rs 500 (cash)
""", name="Sanjay Kadam", age=49, gender="male", hosp="Dr. Nilesh Joshi Clinic", city="Mumbai",
    dx=[("Hypertension, newly diagnosed", None)],
    items=[("Fees", "consultation", None, 500)], total=500)


# ===================== BATCH 2 (t31-t60): ENGLISH =====================

add("t31", "en", "hospital_bill", """
DECCAN GYMKHANA CHILDREN'S CLINIC & NURSING HOME
FC Road, Pune - 411004                        GSTIN 27AAJFD7781K1ZQ
IN-PATIENT BILL                               Bill No: DGC/IP/26/1192
Patient : Baby Arnav Kulkarni        Age : 1 yr 4 mths     Sex : M
Policy No (family floater) : FMG-2026-778120
DOA : 21/11/2026                     DOD : 24/11/2026
Diagnosis : Acute bronchiolitis (J21.9)
Room charges (3 days x 2,400)                    7,200.00
Nebulisation (6 sessions)                          900.00
Paediatrician visits (3)                         1,800.00
Medicines                                        2,145.75
Lab & X-ray (CBC, CRP, CXR)                      1,650.00
Total                                           13,695.75
Round off                                          (0.75)
Net Payable                                     13,695.00
""", name="Arnav Kulkarni", age=1, gender="male", hosp="Deccan Gymkhana Children's Clinic & Nursing Home", city="Pune",
    policy="FMG-2026-778120", adm="2026-11-21", dis="2026-11-24",
    dx=[("Acute bronchiolitis", "J21.9")],
    items=[("Room charges", "room", 3, 7200), ("Nebulisation", "procedure", 6, 900),
           ("Paediatrician visits", "consultation", 3, 1800), ("Medicines", "pharmacy", None, 2145.75),
           ("Lab & X-ray (CBC, CRP, CXR)", "investigation", None, 1650)],
    total=13695.75, net=13695)

add("t32", "en", "discharge_summary", """
HOOGHLY KIDNEY CARE CENTRE
Salt Lake, Kolkata
DISCHARGE SUMMARY - NEPHROLOGY
Name: Mrs. Sujata Bhattacharjee     Age/Sex: 57/F     IP No: HKC/26/0871
Date of Admission: 05/08/2026       Date of Discharge: 11/08/2026
Diagnosis:
  1. Chronic kidney disease stage 5 (N18.5)
  2. Hypertension (I10)
Procedures:
  - Insertion of right internal jugular temporary dialysis catheter (05/08)
  - Creation of left radiocephalic AV fistula (09/08)
Hospital course: 3 sessions of haemodialysis via IJ catheter. Fistula thrill
  present at discharge.
Advice: Maintenance haemodialysis twice weekly, fistula exercises, low salt diet.
""", name="Sujata Bhattacharjee", age=57, gender="female", hosp="Hooghly Kidney Care Centre", city="Kolkata",
    adm="2026-08-05", dis="2026-08-11",
    dx=[("Chronic kidney disease stage 5", "N18.5"), ("Hypertension", "I10")],
    proc=["Insertion of right internal jugular temporary dialysis catheter", "Creation of left radiocephalic AV fistula"])

add("t33", "en", "claim_form", """
SURAKSHA GENERAL INSURANCE CO. LTD. - REIMBURSEMENT CLAIM (PART B)
Hospital : Chamundi Ortho Hospital                 City : Mysuru
Patient  : Revanasiddappa H.        Age : 66        Gender : Male
Policy No : SGI/SNR/2026/118734     Claim No : RMB-26-0103388
Admission : 02/06/2026              Discharge : 07/06/2026
Diagnosis : Primary osteoarthritis, right knee      ICD-10 : M17.1
Procedure : Right total knee replacement (TKR)
Expenses claimed (Rs.)
  Room & nursing ............................ 22,500
  Surgeon & anaesthetist .................... 60,000
  OT charges ................................ 18,000
  Implant (knee prosthesis) ............... 1,15,000
  Medicines ................................. 14,350
  Physiotherapy ............................. 4,500
  Investigations ............................ 7,650
  Total claimed ........................... 2,42,000
""", name="Revanasiddappa H.", age=66, gender="male", hosp="Chamundi Ortho Hospital", city="Mysuru",
    policy="SGI/SNR/2026/118734", claim="RMB-26-0103388", adm="2026-06-02", dis="2026-06-07",
    dx=[("Primary osteoarthritis, right knee", "M17.1")], proc=["Right total knee replacement"],
    items=[("Room & nursing", "room", None, 22500), ("Surgeon & anaesthetist", "procedure", None, 60000),
           ("OT charges", "procedure", None, 18000), ("Implant (knee prosthesis)", "consumables", None, 115000),
           ("Medicines", "pharmacy", None, 14350), ("Physiotherapy", "other", None, 4500),
           ("Investigations", "investigation", None, 7650)],
    total=242000)

add("t34", "en", "pharmacy_bill", """
CHARMINAR HEALTH PHARMACY
Mehdipatnam, Hyderabad                     DL No. TS/HYD/2024/55120
TAX INVOICE   No. CHP-44781                Date: 26/11/2026
Customer: Syeda Farheen
Item                          Qty    Amount
Tab Levothyroxine 50mcg       100    165.00
Tab Calcium + D3               30    240.00
Inj Methylcobalamin (5 amp)     1    410.00
                     Gross Total     815.00
                     Discount 5%      40.75
                     Net Amount      774.25
(CGST 2.5% 18.43 + SGST 2.5% 18.43 included)
""", name="Syeda Farheen", hosp="Charminar Health Pharmacy", city="Hyderabad",
    items=[("Tab Levothyroxine 50mcg", "pharmacy", 100, 165), ("Tab Calcium + D3", "pharmacy", 30, 240),
           ("Inj Methylcobalamin (5 amp)", "pharmacy", 1, 410)],
    total=815, disc=40.75, net=774.25)

add("t35", "en", "lab_report", """
SUKHNA DIAGNOSTICS
Sector 17, Chandigarh
Name: Kanwaljeet Sidhu     Age: 58 Y   Sex: M     Date: 03/12/2026
TEST                     RESULT     UNITS     REF. RANGE
HbA1c                    8.9        %         < 5.7         HIGH
Fasting blood sugar      186        mg/dL     70 - 100      HIGH
Total cholesterol        232        mg/dL     < 200         HIGH
LDL                      151        mg/dL     < 100         HIGH
Impression: Poorly controlled diabetes mellitus with dyslipidaemia.
Billing: HbA1c 550 + FBS 80 + Lipid profile 450 = Rs 1080
""", name="Kanwaljeet Sidhu", age=58, gender="male", hosp="Sukhna Diagnostics", city="Chandigarh",
    dx=[("Poorly controlled diabetes mellitus", None), ("Dyslipidaemia", None)],
    items=[("HbA1c", "investigation", None, 550), ("FBS", "investigation", None, 80),
           ("Lipid profile", "investigation", None, 450)],
    total=1080)

add("t36", "en", "hospital_bill", """
SHALIMAR BAGH MULTISPECIALTY HOSPITAL, DELHI
FINAL BILL                 Bill No: SBM/26/77412          Date: 19/11/2026
Patient: Aditya Malhotra    Age: 31    Sex: Male
DOA: 14/11/2026    DOD: 19/11/2026
Diagnosis: Acute pancreatitis (K85.9)
Room (single, 5 days) ........................ 25,000
Consultation ................................. 6,000
Medicines & IV fluids ........................ 14,600
Investigations (CECT abdomen, amylase, lipase) 12,800
Nursing ...................................... 3,000
Gross total .................................. 61,400
Discount ..................................... 1,400
Net amount ................................... 60,000
Advance paid ................................. 45,000
Balance due at discharge ..................... 15,000
""", name="Aditya Malhotra", age=31, gender="male", hosp="Shalimar Bagh Multispecialty Hospital", city="Delhi",
    adm="2026-11-14", dis="2026-11-19",
    dx=[("Acute pancreatitis", "K85.9")],
    items=[("Room (single, 5 days)", "room", 5, 25000), ("Consultation", "consultation", None, 6000),
           ("Medicines & IV fluids", "pharmacy", None, 14600),
           ("Investigations (CECT abdomen, amylase, lipase)", "investigation", None, 12800),
           ("Nursing", "other", None, 3000)],
    total=61400, disc=1400, net=60000)

add("t37", "en", "discharge_summary", """
MANDOVI DISTRICT HOSPITAL, PANAJI (GOA)
DISCHARGE CARD                               Reg. No. MDH/26/9310
Name: Savio Fernandes      Age: 44    Sex: M
Date of admission: 27-08-2026     Date of discharge: 30-08-2026
Diagnosis: Snake bite (viper) with local cellulitis and coagulopathy - T63.0
Treatment: Anti-snake venom 10 vials, IV antibiotics, limb elevation.
  20-min WBCT normalised on day 2.
Condition on discharge: Stable, swelling reduced.
Advice: Limb elevation, Tab Amoxiclav x 5 days, review in 3 days.
""", name="Savio Fernandes", age=44, gender="male", hosp="Mandovi District Hospital", city="Panaji",
    adm="2026-08-27", dis="2026-08-30",
    dx=[("Snake bite (viper) with local cellulitis and coagulopathy", "T63.0")])

add("t38", "en", "other", """
SWIFT AMBULANCE SERVICES
Aminabad, Lucknow           24x7 Helpline 0522-400-1188
MONEY RECEIPT               No. SAS/2611/442        Date: 09/11/2026
Received from: Rajendra Pal (patient's son)
Patient: Rajendra Pal Sr.
Trip: Aminabad -> KGMU Trauma Centre
Ambulance (ALS) 18 km ...................... 2,700
Oxygen ..................................... 500
Total ...................................... 3,200
Payment: UPI
""", name="Rajendra Pal Sr.", hosp="Swift Ambulance Services", city="Lucknow",
    items=[("Ambulance (ALS) 18 km", "other", None, 2700), ("Oxygen", "consumables", None, 500)],
    total=3200)

add("t39", "en", "claim_form", """
BHARAT RAKSHA HEALTH INSURANCE - CASHLESS FINAL APPROVAL REQUEST
Hospital: Kovai Maternity & Women's Hospital, Coimbatore
Patient: Divya Ramasamy      Age: 27      Sex: Female
Policy No: BRH/GRP/2026/009871          Claim No: CL-CBE-26-4410
DOA: 09/10/2026        DOD: 11/10/2026
Diagnosis: Term pregnancy, single live birth (O80)
Procedure: Normal vaginal delivery with episiotomy
Final bill break-up:
   Delivery package ................ 30,000
   Room upgrade .................... 3,000
   Pharmacy ........................ 2,250
   Baby care ....................... 1,800
   Total ........................... 37,050
""", name="Divya Ramasamy", age=27, gender="female", hosp="Kovai Maternity & Women's Hospital", city="Coimbatore",
    policy="BRH/GRP/2026/009871", claim="CL-CBE-26-4410", adm="2026-10-09", dis="2026-10-11",
    dx=[("Term pregnancy, single live birth", "O80")], proc=["Normal vaginal delivery with episiotomy"],
    items=[("Delivery package", "procedure", None, 30000), ("Room upgrade", "room", None, 3000),
           ("Pharmacy", "pharmacy", None, 2250), ("Baby care", "other", None, 1800)],
    total=37050)

add("t40", "en", "discharge_summary", """
KALINGA NEURO & TRAUMA CENTRE, BHUBANESWAR
DISCHARGE SUMMARY
Patient: Pradeep Mohanty        36 / M        UHID: KNT-26-5512
Admitted: 16 Oct 2026           Discharged: 22 Oct 2026
Diagnosis:
   1. Mild traumatic brain injury with right frontal contusion
   2. Fracture of right clavicle (managed conservatively)
History: Two-wheeler accident, brief LOC. GCS 14/15 on arrival.
Course: Conservative management, serial CT stable. Arm sling for clavicle.
Advice: No driving for 6 weeks, Tab Levetiracetam 500 BD, ortho review in 2 weeks.
""", name="Pradeep Mohanty", age=36, gender="male", hosp="Kalinga Neuro & Trauma Centre", city="Bhubaneswar",
    adm="2026-10-16", dis="2026-10-22",
    dx=[("Mild traumatic brain injury with right frontal contusion", None), ("Fracture of right clavicle", None)])

# ===================== BATCH 2: HINDI =====================

add("t41", "hi", "hospital_bill", """
अवध जीवन चिकित्सालय
गोमती नगर, लखनऊ
अंतिम बिल                       बिल सं.: AJC/26/3318
रोगी: श्रीमती शकुंतला देवी        आयु: 72 वर्ष        लिंग: महिला
भर्ती: 01/10/2026               छुट्टी: 06/10/2026
निदान: निमोनिया (Pneumonia)
विवरण                                    राशि (₹)
कमरा किराया (5 दिन)                          7,500
डॉक्टर विज़िट                                 3,000
दवाइयाँ व इंजेक्शन                            8,240
एक्स-रे व खून की जाँच                         2,160
ऑक्सीजन                                      1,500
कुल                                         22,400
छूट                                             400
देय राशि                                    22,000
""", name="शकुंतला देवी", age=72, gender="female", hosp="अवध जीवन चिकित्सालय", city="लखनऊ",
    adm="2026-10-01", dis="2026-10-06", dx=[("Pneumonia", None)],
    items=[("कमरा किराया", "room", 5, 7500), ("डॉक्टर विज़िट", "consultation", None, 3000),
           ("दवाइयाँ व इंजेक्शन", "pharmacy", None, 8240), ("एक्स-रे व खून की जाँच", "investigation", None, 2160),
           ("ऑक्सीजन", "consumables", None, 1500)],
    total=22400, disc=400, net=22000)

add("t42", "hi", "discharge_summary", """
भोज बाल चिकित्सालय, भोपाल
डिस्चार्ज सारांश
बच्चे का नाम: आरव ठाकुर        उम्र: 9 वर्ष        लिंग: पुरुष
भर्ती: 12 अक्टूबर 2026            छुट्टी: 17 अक्टूबर 2026
निदान: हेपेटाइटिस ए (पीलिया)
विवरण: बच्चे को 5 दिन से बुखार, उल्टी और आँखें पीली थीं। बिलीरुबिन 6.8, SGPT 912।
IV fluids और सहायक उपचार दिया गया। भूख में सुधार।
सलाह: उबला पानी पिएँ, तला-भुना न खाएँ, 1 हफ्ते बाद LFT दोबारा कराएँ।
""", name="आरव ठाकुर", age=9, gender="male", hosp="भोज बाल चिकित्सालय", city="भोपाल",
    adm="2026-10-12", dis="2026-10-17", dx=[("Hepatitis A (jaundice)", None)])

add("t43", "hi", "pharmacy_bill", """
श्री श्याम मेडिकल स्टोर
चाँदपोल बाज़ार, जयपुर
बिल सं. 2231                          दिनांक: 19/11/2026
रोगी: कमला मीणा
दवा                              मात्रा       राशि
अमॉक्सिसिलिन 500 कैप्सूल            15        105.00
पैंटोप्राज़ोल 40 गोली                 15         97.50
खाँसी की सिरप 100ml                  1        115.00
                               कुल          317.50
                               छूट           17.50
                               देय          300.00
""", name="कमला मीणा", hosp="श्री श्याम मेडिकल स्टोर", city="जयपुर",
    items=[("अमॉक्सिसिलिन 500 कैप्सूल", "pharmacy", 15, 105), ("पैंटोप्राज़ोल 40 गोली", "pharmacy", 15, 97.5),
           ("खाँसी की सिरप 100ml", "pharmacy", 1, 115)],
    total=317.5, disc=17.5, net=300)

add("t44", "hi", "claim_form", """
भारत रक्षा हेल्थ इंश्योरेंस – दावा प्रपत्र (भाग ख)
अस्पताल: पाटलिपुत्र सर्जिकल हॉस्पिटल              शहर: पटना
रोगी: विनोद सिंह          आयु: 45          लिंग: पुरुष
पॉलिसी संख्या: BRH/IND/2026/662091         दावा संख्या: CLM-PAT-261190
भर्ती: 03.09.2026          डिस्चार्ज: 05.09.2026
निदान: दाएँ तरफ़ का इंग्वाइनल हर्निया          ICD-10: K40.9
प्रक्रिया: लेप्रोस्कोपिक हर्निया रिपेयर (TEP) मेश के साथ
दावे का विवरण (₹):
   कमरा ............................ 6,000
   सर्जन शुल्क ....................... 30,000
   ओटी .............................. 10,000
   मेश .............................. 8,500
   दवाइयाँ ............................ 4,200
   जाँच .............................. 2,300
   कुल दावा ......................... 61,000
""", name="विनोद सिंह", age=45, gender="male", hosp="पाटलिपुत्र सर्जिकल हॉस्पिटल", city="पटना",
    policy="BRH/IND/2026/662091", claim="CLM-PAT-261190", adm="2026-09-03", dis="2026-09-05",
    dx=[("Right inguinal hernia", "K40.9")], proc=["Laparoscopic inguinal hernia repair (TEP) with mesh"],
    items=[("कमरा", "room", None, 6000), ("सर्जन शुल्क", "procedure", None, 30000), ("ओटी", "procedure", None, 10000),
           ("मेश", "consumables", None, 8500), ("दवाइयाँ", "pharmacy", None, 4200), ("जाँच", "investigation", None, 2300)],
    total=61000)

add("t45", "hi", "lab_report", """
काशी पैथ लैब, वाराणसी
रोगी: श्रीमती गीता पाण्डेय       उम्र: 49 वर्ष       लिंग: महिला
दिनांक: 07/11/2026
जाँच                       परिणाम          सामान्य सीमा
यूरिया                       78 mg/dL        15 - 40
क्रिएटिनिन                   2.4 mg/dL       0.6 - 1.2
पेशाब में पस सेल्स            25-30 /hpf      0 - 5
राय: मूत्र मार्ग संक्रमण (UTI) तथा गुर्दे की कार्यक्षमता में कमी। डॉक्टर से परामर्श लें।
शुल्क: KFT ₹600, Urine R/M ₹150, Urine culture ₹700, कुल ₹1450
""", name="गीता पाण्डेय", age=49, gender="female", hosp="काशी पैथ लैब", city="वाराणसी",
    dx=[("Urinary tract infection", None), ("Impaired kidney function", None)],
    items=[("KFT", "investigation", None, 600), ("Urine R/M", "investigation", None, 150),
           ("Urine culture", "investigation", None, 700)],
    total=1450)

add("t46", "hi", "discharge_summary", """
नर्मदा केयर हॉस्पिटल, जबलपुर
डिस्चार्ज सारांश
नाम: कु. रश्मि पटेल         उम्र: 19 वर्ष         लिंग: स्त्री
पॉलिसी नं.: NRM/26/4471028
भर्ती: 22-09-2026            छुट्टी: 27-09-2026
निदान: डेंगू हेमरेजिक बुखार
उपचार: IV fluids, 2 यूनिट प्लेटलेट चढ़ाई गई। प्लेटलेट 18,000 से बढ़कर 1,05,000।
सलाह: खूब पानी पिएँ, 3 दिन बाद CBC कराएँ, खून आने पर तुरंत आएँ।
""", name="रश्मि पटेल", age=19, gender="female", hosp="नर्मदा केयर हॉस्पिटल", city="जबलपुर",
    policy="NRM/26/4471028", adm="2026-09-22", dis="2026-09-27",
    dx=[("Dengue haemorrhagic fever", None)])

add("t47", "hi", "hospital_bill", """
संगम नेत्र चिकित्सालय, प्रयागराज
डे-केयर बिल                    बिल सं.: SNC/26/905
रोगी: रामआसरे यादव           आयु: 69          लिंग: पुरुष
भर्ती व छुट्टी: 14/08/2026
निदान: मोतियाबिंद (बाईं आँख)
ऑपरेशन: फेको सर्जरी, लेंस (IOL) सहित – बाईं आँख
ऑपरेशन पैकेज                     18,000
लेंस (IOL)                         9,500
दवाइयाँ                              850
कुल                              28,350
""", name="रामआसरे यादव", age=69, gender="male", hosp="संगम नेत्र चिकित्सालय", city="प्रयागराज",
    adm="2026-08-14", dis="2026-08-14",
    dx=[("Cataract, left eye", None)], proc=["Phacoemulsification with IOL, left eye"],
    items=[("ऑपरेशन पैकेज", "procedure", None, 18000), ("लेंस (IOL)", "consumables", None, 9500),
           ("दवाइयाँ", "pharmacy", None, 850)],
    total=28350)

add("t48", "hi", "other", """
डॉ. सुधा अग्रवाल क्लिनिक
होली गेट, मथुरा
ओपीडी पर्ची                           दिनांक: 28/11/2026
रोगी: राधा शर्मा          उम्र: 33          लिंग: महिला
शिकायत: 1 हफ्ते से पेट में जलन और खट्टी डकार
निदान: एसिडिटी (Gastritis)
दवा: Tab Pantoprazole 40 सुबह खाली पेट x 14 दिन
सलाह: मिर्च-मसाला कम, समय पर भोजन।
फीस: ₹400 प्राप्त
""", name="राधा शर्मा", age=33, gender="female", hosp="डॉ. सुधा अग्रवाल क्लिनिक", city="मथुरा",
    dx=[("Gastritis", None)], items=[("फीस", "consultation", None, 400)], total=400)

add("t49", "hi", "discharge_summary", """
महानदी अस्पताल, रायपुर
डिस्चार्ज सारांश
नाम: सुरेश नेताम          उम्र: ४१ वर्ष          लिंग: पुरुष
भर्ती: १०/११/२०२६           छुट्टी: १४/११/२०२६
निदान: फाल्सीपेरम मलेरिया
उपचार: Inj. Artesunate ३ दिन, फिर ACT गोलियाँ। बुखार तीसरे दिन उतरा।
सलाह: दवा का कोर्स पूरा करें, मच्छरदानी का प्रयोग करें।
""", name="सुरेश नेताम", age=41, gender="male", hosp="महानदी अस्पताल", city="रायपुर",
    adm="2026-11-10", dis="2026-11-14", dx=[("Falciparum malaria", None)])

add("t50", "hi", "hospital_bill", """
हिमालय सेवा क्लिनिक, ऋषिकेश
बिल
रोगी: मोहन बिष्ट          आयु: ५४          लिंग: पुरुष
भर्ती: २०/१०/२०२६          छुट्टी: २२/१०/२०२६
निदान: तीव्र दस्त (Acute diarrhoea)
बेड चार्ज (२ दिन)                     १,६००
डॉक्टर फीस                             ८००
ड्रिप व दवाइयाँ                       २,३५०
कुल                                  ४,७५०
""", name="मोहन बिष्ट", age=54, gender="male", hosp="हिमालय सेवा क्लिनिक", city="ऋषिकेश",
    adm="2026-10-20", dis="2026-10-22", dx=[("Acute diarrhoea", None)],
    items=[("बेड चार्ज", "room", 2, 1600), ("डॉक्टर फीस", "consultation", None, 800),
           ("ड्रिप व दवाइयाँ", "pharmacy", None, 2350)],
    total=4750)

# ===================== BATCH 2: HINGLISH =====================

add("t51", "hinglish", "hospital_bill", """
AHILYA CHEST HOSPITAL, INDORE
Final Bill no. ACH-6620
Patient: Nitin Joshi     29 / M
Bharti: 02/12/2026       Chutti: 04/12/2026
Bimari: Acute exacerbation of bronchial asthma
  Room (2 din) ........................ 3,000
  Nebulization ........................ 1,200
  Doctor visit ........................ 1,600
  Dawaiyan ............................ 2,700
  Total ............................... 8,500
Note: Mareez ko raat mein saans phoolne ki shikayat thi. Inhaler roz time pe lena hai,
dhool aur dhuen se bachna hai.
""", name="Nitin Joshi", age=29, gender="male", hosp="Ahilya Chest Hospital", city="Indore",
    adm="2026-12-02", dis="2026-12-04", dx=[("Acute exacerbation of bronchial asthma", None)],
    items=[("Room", "room", 2, 3000), ("Nebulization", "procedure", None, 1200),
           ("Doctor visit", "consultation", None, 1600), ("Dawaiyan", "pharmacy", None, 2700)],
    total=8500)

add("t52", "hinglish", "discharge_summary", """
ARAVALI SURGICAL HOSPITAL, GURUGRAM
Discharge Summary
Patient: Mrs. Meenakshi Yadav     Age: 47     Sex: F
Policy No: SGI/HL/2026/0099123
Admit: 20-09-2026        Discharge: 22-09-2026
Diagnosis: Cholelithiasis with chronic cholecystitis (K80.1)
Operation: Laparoscopic cholecystectomy (21-09-2026)
Mareez ko 6 mahine se khana khane ke baad pet ke upar dard hota tha. USG mein pathri mili.
Operation theek raha, drain nahi lagaya.
Salah: Halka khana khayein, ghee-tel kam, 7 din baad tanke check karwayein.
""", name="Meenakshi Yadav", age=47, gender="female", hosp="Aravali Surgical Hospital", city="Gurugram",
    policy="SGI/HL/2026/0099123", adm="2026-09-20", dis="2026-09-22",
    dx=[("Cholelithiasis with chronic cholecystitis", "K80.1")], proc=["Laparoscopic cholecystectomy"])

add("t53", "hinglish", "pharmacy_bill", """
TAPI MEDICAL, SURAT
Bill no 5512                 Tarikh: 22/11/2026
Mareez: Mansukhbhai Patel (umar 70)
Dawai                         Qty      Rakam
Tab Metformin 1000             60     120.00
Tab Sitagliptin 50             30     690.00
Tab Rosuvastatin 10            30     255.00
                       Total         1065.00
                       Discount        65.00
                       Net           1000.00
Note: Sugar ki dawai khane ke saath leni hai, roz walk karein.
""", name="Mansukhbhai Patel", age=70, hosp="Tapi Medical", city="Surat",
    items=[("Tab Metformin 1000", "pharmacy", 60, 120), ("Tab Sitagliptin 50", "pharmacy", 30, 690),
           ("Tab Rosuvastatin 10", "pharmacy", 30, 255)],
    total=1065, disc=65, net=1000)

add("t54", "hinglish", "claim_form", """
BHARAT RAKSHA HEALTH INSURANCE - CASHLESS PRE-AUTH REQUEST
Hospital: Gomti Heart Institute, Lucknow
Patient: Anwar Hussain        Age: 63       Male
Policy No: BRH/SNR/2026/220871
Planned admission: 29/11/2026
Diagnosis: Triple vessel coronary artery disease (I25.1)
Proposed treatment: PTCA with 2 stents
History: Mareez ko 2 mahine se chalne par seene mein dard hota hai, aaram karne se theek
ho jata hai. Angiography mein teen nason mein blockage mila.
Estimated cost:
   PTCA package ....................... 1,80,000
   Stents (2) ......................... 70,000
   Room & ICU ......................... 25,000
   Medicines .......................... 15,000
   Total estimate ..................... 2,90,000
""", name="Anwar Hussain", age=63, gender="male", hosp="Gomti Heart Institute", city="Lucknow",
    policy="BRH/SNR/2026/220871", adm="2026-11-29",
    dx=[("Triple vessel coronary artery disease", "I25.1")], proc=["PTCA with 2 stents"],
    items=[("PTCA package", "procedure", None, 180000), ("Stents (2)", "consumables", 2, 70000),
           ("Room & ICU", "room", None, 25000), ("Medicines", "pharmacy", None, 15000)],
    total=290000)

add("t55", "hinglish", "lab_report", """
PINK CITY PATH LAB, JAIPUR
Patient: Vikramaditya Shekhawat       M / 40        Date: 30/11/2026
LIVER FUNCTION TEST
  SGPT (ALT)      145   U/L    (< 40)    HIGH
  SGOT (AST)       98   U/L    (< 40)    HIGH
  Bilirubin total  0.9  mg/dL
Remarks: Liver enzymes badhe hue hain, fatty liver ki sambhavna hai. USG abdomen karayein
aur doctor se milein. Sharab se parhez karein.
Charges: LFT Rs 700
""", name="Vikramaditya Shekhawat", age=40, gender="male", hosp="Pink City Path Lab", city="Jaipur",
    dx=[("Probable fatty liver", None)], items=[("LFT", "investigation", None, 700)], total=700)

add("t56", "hinglish", "hospital_bill", """
RAJENDRA NAGAR EMERGENCY HOSPITAL, PATNA
Emergency / Day-care Bill        Date: 18/11/2026
Patient: Golu Paswan      12 saal      M
Bimari: Kutte ka kaatna (dog bite), category III
Bachche ke pair pe gehra ghaav tha. Ghaav saaf karke dressing ki gayi.
  ARV injection (dose 1) ............. 450
  Immunoglobulin (RIG) ............... 2,800
  Dressing ........................... 300
  Emergency charges .................. 500
  Total .............................. 4,050
Agla ARV dose: 3rd, 7th aur 28th din pe lagwana hai.
""", name="Golu Paswan", age=12, gender="male", hosp="Rajendra Nagar Emergency Hospital", city="Patna",
    adm="2026-11-18", dis="2026-11-18", dx=[("Dog bite, category III", None)],
    items=[("ARV injection (dose 1)", "pharmacy", None, 450), ("Immunoglobulin (RIG)", "pharmacy", None, 2800),
           ("Dressing", "procedure", None, 300), ("Emergency charges", "other", None, 500)],
    total=4050)

add("t57", "hinglish", "discharge_summary", """
VIDARBHA MEDICAL HOSPITAL, NAGPUR
Discharge Summary
Naam: Shankar Uikey        Umar: 52        Purush
Admit: 12/05/2026          Discharge: 15/05/2026
Diagnosis: 1. Heat stroke   2. Acute kidney injury
Mareez dopahar mein khet mein kaam karte hue behosh ho gaye the. Temperature 106 F tha.
Cooling aur IV fluids diye gaye, creatinine 3.1 se 1.2 pe aaya.
Salah: Dhoop mein kaam na karein, paani aur ORS zyada piyein.
""", name="Shankar Uikey", age=52, gender="male", hosp="Vidarbha Medical Hospital", city="Nagpur",
    adm="2026-05-12", dis="2026-05-15", dx=[("Heat stroke", None), ("Acute kidney injury", None)])

add("t58", "hinglish", "claim_form", """
REIMBURSEMENT CLAIM FORM
Hospital: Ambala Bone & Joint Clinic, Ambala
Patient: Jaspreet Kaur Gill, umar 38, female
Policy No: NEI/26/HL/91277        Claim No: RMB-26-0108812
Bharti: 07/07/2026         Chutti: 08/07/2026
Bimari: Distal radius fracture, left wrist (S52.5)
Operation: Closed reduction aur K-wire fixation, left wrist
Claim details:
  Surgery ............................ 25,000
  Room ............................... 3,500
  Dawaiyan ........................... 1,900
  X-ray .............................. 1,200
  Total claim ........................ 31,600
Ghoshna: Saari jaankari sahi hai, original bills saath mein hain.
""", name="Jaspreet Kaur Gill", age=38, gender="female", hosp="Ambala Bone & Joint Clinic", city="Ambala",
    policy="NEI/26/HL/91277", claim="RMB-26-0108812", adm="2026-07-07", dis="2026-07-08",
    dx=[("Distal radius fracture, left wrist", "S52.5")], proc=["Closed reduction and K-wire fixation, left wrist"],
    items=[("Surgery", "procedure", None, 25000), ("Room", "room", None, 3500),
           ("Dawaiyan", "pharmacy", None, 1900), ("X-ray", "investigation", None, 1200)],
    total=31600)

add("t59", "hinglish", "other", """
DR. KAVITA SAXENA CLINIC, KOTA
MEDICAL CERTIFICATE                         Date: 25/11/2026
Certify kiya jata hai ki Mr. Lokesh Meghwal (umar 22, male) ko viral fever hai
aur woh 23/11/2026 se mere ilaj mein hain. Unhe 5 din aaram ki salah di gayi hai.
Woh 28/11/2026 se college ja sakte hain.
Sign & stamp
""", name="Lokesh Meghwal", age=22, gender="male", hosp="Dr. Kavita Saxena Clinic", city="Kota",
    dx=[("Viral fever", None)])

add("t60", "hinglish", "lab_report", """
DADAR DIAGNOSTICS, MUMBAI
Patient: Snehal Pawar       F / 26       Sample: 04/12/2026
  Dengue NS1 antigen ........ POSITIVE
  Dengue IgM ................ Negative
  Platelets ................. 1,32,000 /cumm
History: Mareez ko 2 din se tez bukhar hai aur body pain bhi hai.
Remarks: Dengue ka early stage lagta hai. Platelet roz check karayein, paani zyada piyein.
Charges: NS1 Rs 600, CBC Rs 250, Total Rs 850
""", name="Snehal Pawar", age=26, gender="female", hosp="Dadar Diagnostics", city="Mumbai",
    dx=[("Early dengue infection", None)],
    items=[("NS1", "investigation", None, 600), ("CBC", "investigation", None, 250)], total=850)


def main():
    with open(HERE / "gold.jsonl", "w", encoding="utf-8") as fh:
        for d in DOCS:
            fh.write(json.dumps(d, ensure_ascii=False) + "\n")
    lines = ["# Test set review (v1)", "",
             "Check each label against its document. Mark problems inline, then fix them in `test_docs.py` (the source of truth).", ""]
    for d in DOCS:
        g = d["gold"]
        lines += [f"## {d['id']}: {g['language']} / {g['document_type']}", "", "```", d["document"], "```", "",
                  "```json", json.dumps(g, ensure_ascii=False, indent=2), "```", "", ("- [x] label checked" if d["id"] in REVIEWED else "- [ ] label checked (agent pre-checked; awaiting your review)" if d["id"] in AGENT_REVIEWED else "- [ ] label checked"), ""]
    (HERE / "REVIEW.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {len(DOCS)} docs -> gold.jsonl, REVIEW.md ({len(REVIEWED)} reviewed)")


if __name__ == "__main__":
    main()
