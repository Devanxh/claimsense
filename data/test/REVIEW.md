# Test set review (v1)

Check each label against its document. Mark problems inline, then fix them in `test_docs.py` (the source of truth).

## t01: en / hospital_bill

```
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
```

```json
{
  "document_type": "hospital_bill",
  "language": "en",
  "patient": {
    "name": "Venkatesh Gowda",
    "age": 61,
    "gender": "male"
  },
  "hospital": {
    "name": "Narayani Heart & Multispeciality Hospital",
    "city": "Bengaluru"
  },
  "policy_number": "SGI/HL/2026/0045571",
  "claim_number": "CL-26-118290",
  "admission_date": "2026-10-14",
  "discharge_date": "2026-10-18",
  "diagnoses": [
    {
      "description": "Acute anterior wall ST-elevation myocardial infarction",
      "icd10": "I21.0"
    },
    {
      "description": "Type 2 diabetes mellitus",
      "icd10": "E11.9"
    }
  ],
  "procedures": [
    "PTCA with drug-eluting stent to LAD"
  ],
  "line_items": [
    {
      "description": "Room Rent - Twin Sharing",
      "category": "room",
      "quantity": 4,
      "amount": 18000
    },
    {
      "description": "ICCU Charges",
      "category": "room",
      "quantity": 1,
      "amount": 9500
    },
    {
      "description": "Cath Lab / PTCA Procedure",
      "category": "procedure",
      "quantity": 1,
      "amount": 135000
    },
    {
      "description": "Drug Eluting Stent",
      "category": "consumables",
      "quantity": 1,
      "amount": 38500
    },
    {
      "description": "Pharmacy & Medicines",
      "category": "pharmacy",
      "quantity": null,
      "amount": 22340.5
    },
    {
      "description": "Investigations (ECG, Echo, Trop-I, Lipid)",
      "category": "investigation",
      "quantity": null,
      "amount": 11200
    },
    {
      "description": "Consultant Visits",
      "category": "consultation",
      "quantity": 6,
      "amount": 7200
    }
  ],
  "total_amount": 241740.5,
  "discount": 5000,
  "net_payable": 236740.5,
  "currency": "INR"
}
```

- [x] label checked

## t02: en / discharge_summary

```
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
```

```json
{
  "document_type": "discharge_summary",
  "language": "en",
  "patient": {
    "name": "Kamala Subramanian",
    "age": 68,
    "gender": "female"
  },
  "hospital": {
    "name": "Meenakshi Eye Care Centre",
    "city": "Madurai"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": "2026-09-02",
  "discharge_date": "2026-09-02",
  "diagnoses": [
    {
      "description": "Age-related cataract, right eye",
      "icd10": "H25.9"
    }
  ],
  "procedures": [
    "Phacoemulsification with foldable IOL implantation, right eye"
  ],
  "line_items": [],
  "total_amount": null,
  "discount": null,
  "net_payable": null,
  "currency": "INR"
}
```

- [x] label checked

## t03: en / pharmacy_bill

```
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
```

```json
{
  "document_type": "pharmacy_bill",
  "language": "en",
  "patient": {
    "name": "Anirban Ghoshal",
    "age": null,
    "gender": null
  },
  "hospital": {
    "name": "Arogya Medical Stores",
    "city": "Kolkata"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": null,
  "discharge_date": null,
  "diagnoses": [],
  "procedures": [],
  "line_items": [
    {
      "description": "Tab Metformin 500mg",
      "category": "pharmacy",
      "quantity": 30,
      "amount": 63
    },
    {
      "description": "Tab Glimepiride 1mg",
      "category": "pharmacy",
      "quantity": 30,
      "amount": 135
    },
    {
      "description": "Cap Pantoprazole 40mg",
      "category": "pharmacy",
      "quantity": 15,
      "amount": 123
    },
    {
      "description": "Insulin Glargine 100IU/ml pen",
      "category": "pharmacy",
      "quantity": 1,
      "amount": 845
    },
    {
      "description": "Glucometer strips (50)",
      "category": "consumables",
      "quantity": 1,
      "amount": 899
    }
  ],
  "total_amount": 2065,
  "discount": 206.5,
  "net_payable": 1858.5,
  "currency": "INR"
}
```

- [x] label checked

## t04: en / claim_form

```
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
```

```json
{
  "document_type": "claim_form",
  "language": "en",
  "patient": {
    "name": "Mohammed Zubair Qadri",
    "age": 34,
    "gender": "male"
  },
  "hospital": {
    "name": "Deccan Ortho & Trauma Centre",
    "city": "Hyderabad"
  },
  "policy_number": "SGI-IND-77120934",
  "claim_number": "INT/2026/0091127",
  "admission_date": "2026-08-21",
  "discharge_date": "2026-08-26",
  "diagnoses": [
    {
      "description": "Closed fracture of shaft of right femur following road traffic accident",
      "icd10": "S72.3"
    }
  ],
  "procedures": [
    "Closed reduction and internal fixation with intramedullary nailing, right femur"
  ],
  "line_items": [
    {
      "description": "Room, boarding & nursing",
      "category": "room",
      "quantity": null,
      "amount": 14500
    },
    {
      "description": "Surgeon / Anaesthetist fees",
      "category": "procedure",
      "quantity": null,
      "amount": 35000
    },
    {
      "description": "OT charges",
      "category": "procedure",
      "quantity": null,
      "amount": 12000
    },
    {
      "description": "Implants (IM nail)",
      "category": "consumables",
      "quantity": null,
      "amount": 28600
    },
    {
      "description": "Medicines & consumables",
      "category": "pharmacy",
      "quantity": null,
      "amount": 9870
    },
    {
      "description": "Investigations (X-ray, CT)",
      "category": "investigation",
      "quantity": null,
      "amount": 6250
    }
  ],
  "total_amount": 106220,
  "discount": null,
  "net_payable": null,
  "currency": "INR"
}
```

- [x] label checked

## t05: en / lab_report

```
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
```

```json
{
  "document_type": "lab_report",
  "language": "en",
  "patient": {
    "name": "Ananya Srivastava",
    "age": 27,
    "gender": "female"
  },
  "hospital": {
    "name": "Avadh Diagnostics & Pathology",
    "city": "Lucknow"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": null,
  "discharge_date": null,
  "diagnoses": [
    {
      "description": "Dengue fever with thrombocytopenia",
      "icd10": null
    }
  ],
  "procedures": [],
  "line_items": [],
  "total_amount": null,
  "discount": null,
  "net_payable": null,
  "currency": "INR"
}
```

- [x] label checked

## t06: en / hospital_bill

```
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
```

```json
{
  "document_type": "hospital_bill",
  "language": "en",
  "patient": {
    "name": "Ramesh Prasad Yadav",
    "age": 45,
    "gender": "male"
  },
  "hospital": {
    "name": "Shiv Shakti Nursing Home",
    "city": "Patna"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": "2026-10-09",
  "discharge_date": "2026-10-13",
  "diagnoses": [
    {
      "description": "Enteric fever (typhoid)",
      "icd10": null
    }
  ],
  "procedures": [],
  "line_items": [
    {
      "description": "Bed charge",
      "category": "room",
      "quantity": 4,
      "amount": 4000
    },
    {
      "description": "Doctor visit",
      "category": "consultation",
      "quantity": null,
      "amount": 2000
    },
    {
      "description": "Medicine",
      "category": "pharmacy",
      "quantity": null,
      "amount": 3650
    },
    {
      "description": "Pathology (Widal, CBC, LFT)",
      "category": "investigation",
      "quantity": null,
      "amount": 1450
    },
    {
      "description": "Nursing / Misc",
      "category": "other",
      "quantity": null,
      "amount": 800
    }
  ],
  "total_amount": 11900,
  "discount": null,
  "net_payable": 11900,
  "currency": "INR"
}
```

- [x] label checked

## t07: en / discharge_summary

```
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
```

```json
{
  "document_type": "discharge_summary",
  "language": "en",
  "patient": {
    "name": "Ritika Pandey",
    "age": 29,
    "gender": "female"
  },
  "hospital": {
    "name": "Shekhawati Women & Child Hospital",
    "city": "Jaipur"
  },
  "policy_number": "ASH/26/5562019",
  "claim_number": null,
  "admission_date": "2026-07-17",
  "discharge_date": "2026-07-21",
  "diagnoses": [
    {
      "description": "Term pregnancy with previous caesarean section, delivered by elective repeat LSCS",
      "icd10": "O82"
    }
  ],
  "procedures": [
    "Elective lower segment caesarean section"
  ],
  "line_items": [],
  "total_amount": null,
  "discount": null,
  "net_payable": null,
  "currency": "INR"
}
```

- [x] label checked

## t08: en / hospital_bill

```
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
```

```json
{
  "document_type": "hospital_bill",
  "language": "en",
  "patient": {
    "name": "Hitesh Vaghela",
    "age": 42,
    "gender": "male"
  },
  "hospital": {
    "name": "Sabarmati Urology Hospital Pvt Ltd",
    "city": "Ahmedabad"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": "2026-03-03",
  "discharge_date": "2026-03-05",
  "diagnoses": [
    {
      "description": "Right lower ureteric calculus",
      "icd10": "N20.1"
    }
  ],
  "procedures": [
    "Ureteroscopic lithotripsy (URSL) with DJ stenting, right"
  ],
  "line_items": [
    {
      "description": "Package - URSL",
      "category": "procedure",
      "quantity": 1,
      "amount": 55000
    },
    {
      "description": "DJ Stent",
      "category": "consumables",
      "quantity": 1,
      "amount": 4200
    },
    {
      "description": "Extra Medicines (outside package)",
      "category": "pharmacy",
      "quantity": null,
      "amount": 1865
    },
    {
      "description": "CT KUB (pre-op)",
      "category": "investigation",
      "quantity": null,
      "amount": 3500
    }
  ],
  "total_amount": 64565,
  "discount": null,
  "net_payable": 64565,
  "currency": "INR"
}
```

- [ ] label checked

## t09: en / claim_form

```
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
```

```json
{
  "document_type": "claim_form",
  "language": "en",
  "patient": {
    "name": "Tanvi Mehrotra",
    "age": 22,
    "gender": "female"
  },
  "hospital": {
    "name": "Yamuna Vihar Multispeciality Hospital",
    "city": "Delhi"
  },
  "policy_number": "BRH/FAM/2026/883104",
  "claim_number": null,
  "admission_date": "2026-11-29",
  "discharge_date": null,
  "diagnoses": [
    {
      "description": "Dengue fever with thrombocytopenia",
      "icd10": "A90"
    }
  ],
  "procedures": [],
  "line_items": [
    {
      "description": "Room rent",
      "category": "room",
      "quantity": 4,
      "amount": 12000
    },
    {
      "description": "Medicines",
      "category": "pharmacy",
      "quantity": null,
      "amount": 8000
    },
    {
      "description": "Investigations",
      "category": "investigation",
      "quantity": null,
      "amount": 6500
    },
    {
      "description": "Consultation",
      "category": "consultation",
      "quantity": null,
      "amount": 4000
    }
  ],
  "total_amount": 30500,
  "discount": null,
  "net_payable": null,
  "currency": "INR"
}
```

- [ ] label checked

## t10: en / pharmacy_bill

```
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
```

```json
{
  "document_type": "pharmacy_bill",
  "language": "en",
  "patient": {
    "name": "V. Kanagavalli",
    "age": 74,
    "gender": null
  },
  "hospital": {
    "name": "Sri Venkateswara Pharmacy",
    "city": "Chennai"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": null,
  "discharge_date": null,
  "diagnoses": [],
  "procedures": [],
  "line_items": [
    {
      "description": "Tab Ecosprin 75",
      "category": "pharmacy",
      "quantity": 30,
      "amount": 54
    },
    {
      "description": "Tab Atorva 20",
      "category": "pharmacy",
      "quantity": 30,
      "amount": 312
    },
    {
      "description": "Tab Metoprolol XL 25",
      "category": "pharmacy",
      "quantity": 30,
      "amount": 198.6
    },
    {
      "description": "Tab Clopidogrel 75",
      "category": "pharmacy",
      "quantity": 30,
      "amount": 285
    }
  ],
  "total_amount": 849.6,
  "discount": null,
  "net_payable": 849.6,
  "currency": "INR"
}
```

- [ ] label checked

## t11: en / discharge_summary

```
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
```

```json
{
  "document_type": "discharge_summary",
  "language": "en",
  "patient": {
    "name": "Jacob Puthenpurackal",
    "age": 79,
    "gender": "male"
  },
  "hospital": {
    "name": "Periyar Medical Mission Hospital",
    "city": "Kochi"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": "2026-11-01",
  "discharge_date": "2026-11-08",
  "diagnoses": [
    {
      "description": "Community acquired pneumonia, right lower lobe",
      "icd10": null
    },
    {
      "description": "Type 2 respiratory failure",
      "icd10": null
    },
    {
      "description": "Chronic obstructive pulmonary disease",
      "icd10": null
    }
  ],
  "procedures": [],
  "line_items": [],
  "total_amount": null,
  "discount": null,
  "net_payable": null,
  "currency": "INR"
}
```

- [ ] label checked

## t12: en / hospital_bill

```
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
```

```json
{
  "document_type": "hospital_bill",
  "language": "en",
  "patient": {
    "name": "Zoya Siddiqui",
    "age": 8,
    "gender": "female"
  },
  "hospital": {
    "name": "Upper Lake Children's Hospital",
    "city": "Bhopal"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": "2026-06-22",
  "discharge_date": "2026-06-22",
  "diagnoses": [
    {
      "description": "Acute gastroenteritis with mild dehydration",
      "icd10": null
    }
  ],
  "procedures": [],
  "line_items": [
    {
      "description": "IV fluids & cannulation",
      "category": "procedure",
      "quantity": null,
      "amount": 1200
    },
    {
      "description": "Emergency consultation",
      "category": "consultation",
      "quantity": null,
      "amount": 800
    },
    {
      "description": "Medicines",
      "category": "pharmacy",
      "quantity": null,
      "amount": 640
    },
    {
      "description": "Stool R/M, CBC",
      "category": "investigation",
      "quantity": null,
      "amount": 550
    }
  ],
  "total_amount": 3190,
  "discount": 190,
  "net_payable": 3000,
  "currency": "INR"
}
```

- [ ] label checked

## t13: en / lab_report

```
SURYA PATH LAB
Adajan, Surat                        RECEIPT CUM REPORT      Lab No: 88213
Patient: Kiran Desai       Sex/Age: M / 51 Y      Date: 19/09/2026
Ref: Self
MALARIA PARASITE - Rapid card (Pf/Pv Ag) : P. falciparum DETECTED
PERIPHERAL SMEAR : Ring forms of P. falciparum seen
CBC : Hb 11.8, TLC 6,400, Platelets 1,12,000
Impression : Plasmodium falciparum malaria
Charges : Malaria Ag card 450 | Peripheral smear 150 | CBC 300 | Total 900 (paid)
```

```json
{
  "document_type": "lab_report",
  "language": "en",
  "patient": {
    "name": "Kiran Desai",
    "age": 51,
    "gender": "male"
  },
  "hospital": {
    "name": "Surya Path Lab",
    "city": "Surat"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": null,
  "discharge_date": null,
  "diagnoses": [
    {
      "description": "Plasmodium falciparum malaria",
      "icd10": null
    }
  ],
  "procedures": [],
  "line_items": [
    {
      "description": "Malaria Ag card",
      "category": "investigation",
      "quantity": null,
      "amount": 450
    },
    {
      "description": "Peripheral smear",
      "category": "investigation",
      "quantity": null,
      "amount": 150
    },
    {
      "description": "CBC",
      "category": "investigation",
      "quantity": null,
      "amount": 300
    }
  ],
  "total_amount": 900,
  "discount": null,
  "net_payable": 900,
  "currency": "INR"
}
```

- [ ] label checked

## t14: en / other

```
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
```

```json
{
  "document_type": "other",
  "language": "en",
  "patient": {
    "name": "Vaishali Kale",
    "age": 38,
    "gender": "female"
  },
  "hospital": {
    "name": "Orange City Clinic",
    "city": "Nagpur"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": null,
  "discharge_date": null,
  "diagnoses": [
    {
      "description": "Viral fever",
      "icd10": null
    }
  ],
  "procedures": [],
  "line_items": [
    {
      "description": "Consultation fee",
      "category": "consultation",
      "quantity": null,
      "amount": 600
    }
  ],
  "total_amount": 600,
  "discount": null,
  "net_payable": 600,
  "currency": "INR"
}
```

- [ ] label checked

## t15: en / discharge_summary

```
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
```

```json
{
  "document_type": "discharge_summary",
  "language": "en",
  "patient": {
    "name": "Bikash Saikia",
    "age": 19,
    "gender": "male"
  },
  "hospital": {
    "name": "Brahmaputra Hospital & Research Centre",
    "city": "Guwahati"
  },
  "policy_number": "NEI/26/HL/77310",
  "claim_number": "GM-2026-55102",
  "admission_date": "2026-10-12",
  "discharge_date": "2026-10-15",
  "diagnoses": [
    {
      "description": "Acute appendicitis",
      "icd10": "K35.80"
    }
  ],
  "procedures": [
    "Laparoscopic appendicectomy"
  ],
  "line_items": [],
  "total_amount": null,
  "discount": null,
  "net_payable": null,
  "currency": "INR"
}
```

- [ ] label checked

## t16: hi / hospital_bill

```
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
```

```json
{
  "document_type": "hospital_bill",
  "language": "hi",
  "patient": {
    "name": "रामकिशोर मिश्रा",
    "age": 47,
    "gender": "male"
  },
  "hospital": {
    "name": "गंगा सेवा अस्पताल",
    "city": "वाराणसी"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": "2026-09-12",
  "discharge_date": "2026-09-16",
  "diagnoses": [
    {
      "description": "Malaria (Plasmodium vivax)",
      "icd10": null
    }
  ],
  "procedures": [],
  "line_items": [
    {
      "description": "कमरा किराया",
      "category": "room",
      "quantity": 4,
      "amount": 6000
    },
    {
      "description": "डॉक्टर परामर्श",
      "category": "consultation",
      "quantity": null,
      "amount": 2400
    },
    {
      "description": "दवाइयाँ",
      "category": "pharmacy",
      "quantity": null,
      "amount": 4780
    },
    {
      "description": "जाँच (MP card, CBC, LFT)",
      "category": "investigation",
      "quantity": null,
      "amount": 1620
    }
  ],
  "total_amount": 14800,
  "discount": 800,
  "net_payable": 14000,
  "currency": "INR"
}
```

- [ ] label checked

## t17: hi / discharge_summary

```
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
```

```json
{
  "document_type": "discharge_summary",
  "language": "hi",
  "patient": {
    "name": "सरला जैन",
    "age": 63,
    "gender": "female"
  },
  "hospital": {
    "name": "मालवा मल्टीस्पेशलिटी हॉस्पिटल",
    "city": "इंदौर"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": "2026-11-03",
  "discharge_date": "2026-11-09",
  "diagnoses": [
    {
      "description": "Infected diabetic foot ulcer, left foot",
      "icd10": null
    },
    {
      "description": "Uncontrolled type 2 diabetes mellitus",
      "icd10": null
    }
  ],
  "procedures": [
    "Surgical debridement of left foot ulcer"
  ],
  "line_items": [],
  "total_amount": null,
  "discount": null,
  "net_payable": null,
  "currency": "INR"
}
```

- [ ] label checked

## t18: hi / pharmacy_bill

```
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
```

```json
{
  "document_type": "pharmacy_bill",
  "language": "hi",
  "patient": {
    "name": "बैजनाथ चौरसिया",
    "age": null,
    "gender": null
  },
  "hospital": {
    "name": "जय माँ तारा मेडिकल हॉल",
    "city": "पटना"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": null,
  "discharge_date": null,
  "diagnoses": [],
  "procedures": [],
  "line_items": [
    {
      "description": "Azithromycin 500 टैबलेट",
      "category": "pharmacy",
      "quantity": 3,
      "amount": 120
    },
    {
      "description": "Paracetamol 650 टैबलेट",
      "category": "pharmacy",
      "quantity": 10,
      "amount": 30
    },
    {
      "description": "ORS पैकेट",
      "category": "pharmacy",
      "quantity": 5,
      "amount": 100
    },
    {
      "description": "Cetirizine 10 टैबलेट",
      "category": "pharmacy",
      "quantity": 10,
      "amount": 25
    }
  ],
  "total_amount": 275,
  "discount": null,
  "net_payable": 275,
  "currency": "INR"
}
```

- [ ] label checked

## t19: hi / claim_form

```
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
```

```json
{
  "document_type": "claim_form",
  "language": "hi",
  "patient": {
    "name": "दिनेश साहू",
    "age": 52,
    "gender": "male"
  },
  "hospital": {
    "name": "छत्तीसगढ़ ऑर्थो केयर",
    "city": "रायपुर"
  },
  "policy_number": "BRH/IND/2026/440918",
  "claim_number": "CLM-RPR-260778",
  "admission_date": "2026-10-05",
  "discharge_date": "2026-10-10",
  "diagnoses": [
    {
      "description": "Closed fracture of right tibia due to fall",
      "icd10": "S82.2"
    }
  ],
  "procedures": [
    "Open reduction and internal fixation (ORIF) with plating"
  ],
  "line_items": [
    {
      "description": "कमरा व नर्सिंग",
      "category": "room",
      "quantity": null,
      "amount": 10000
    },
    {
      "description": "सर्जन व एनेस्थीसिया शुल्क",
      "category": "procedure",
      "quantity": null,
      "amount": 25000
    },
    {
      "description": "ओटी शुल्क",
      "category": "procedure",
      "quantity": null,
      "amount": 8000
    },
    {
      "description": "इम्प्लांट (प्लेट व स्क्रू)",
      "category": "consumables",
      "quantity": null,
      "amount": 18500
    },
    {
      "description": "दवाइयाँ",
      "category": "pharmacy",
      "quantity": null,
      "amount": 7300
    },
    {
      "description": "एक्स-रे व जाँच",
      "category": "investigation",
      "quantity": null,
      "amount": 3200
    }
  ],
  "total_amount": 72000,
  "discount": null,
  "net_payable": null,
  "currency": "INR"
}
```

- [ ] label checked

## t20: hi / lab_report

```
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
```

```json
{
  "document_type": "lab_report",
  "language": "hi",
  "patient": {
    "name": "प्रिया चौहान",
    "age": 16,
    "gender": "female"
  },
  "hospital": {
    "name": "ताज पैथोलॉजी लैब",
    "city": "आगरा"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": null,
  "discharge_date": null,
  "diagnoses": [
    {
      "description": "Probable typhoid fever",
      "icd10": null
    }
  ],
  "procedures": [],
  "line_items": [
    {
      "description": "Widal",
      "category": "investigation",
      "quantity": null,
      "amount": 250
    },
    {
      "description": "CBC",
      "category": "investigation",
      "quantity": null,
      "amount": 300
    }
  ],
  "total_amount": 550,
  "discount": null,
  "net_payable": 550,
  "currency": "INR"
}
```

- [ ] label checked

## t21: hi / discharge_summary

```
दून सेवा चिकित्सालय, देहरादून
छुट्टी पर्ची / डिस्चार्ज सारांश
नाम: महेश नेगी         उम्र: 70 वर्ष         लिंग: पुरुष
भर्ती: 18-11-2026          छुट्टी: 24-11-2026
निदान: वायरल निमोनिया, हाइपोक्सिया के साथ
उपचार: ऑक्सीजन थेरेपी, नेबुलाइज़ेशन, IV fluids व एंटीबायोटिक।
SpO2 भर्ती के समय 86% थी, छुट्टी के समय 95% (room air)।
सलाह: भाप लें, गर्म पानी पिएँ, 5 दिन बाद दिखाएँ। साँस फूलने पर तुरंत आएँ।
```

```json
{
  "document_type": "discharge_summary",
  "language": "hi",
  "patient": {
    "name": "महेश नेगी",
    "age": 70,
    "gender": "male"
  },
  "hospital": {
    "name": "दून सेवा चिकित्सालय",
    "city": "देहरादून"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": "2026-11-18",
  "discharge_date": "2026-11-24",
  "diagnoses": [
    {
      "description": "Viral pneumonia with hypoxia",
      "icd10": null
    }
  ],
  "procedures": [],
  "line_items": [],
  "total_amount": null,
  "discount": null,
  "net_payable": null,
  "currency": "INR"
}
```

- [ ] label checked

## t22: hi / hospital_bill

```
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
```

```json
{
  "document_type": "hospital_bill",
  "language": "hi",
  "patient": {
    "name": "अनीता यादव",
    "age": 26,
    "gender": "female"
  },
  "hospital": {
    "name": "राप्ती मातृ एवं शिशु चिकित्सालय",
    "city": "गोरखपुर"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": "2026-11-08",
  "discharge_date": "2026-11-12",
  "diagnoses": [
    {
      "description": "Fetal distress during labour",
      "icd10": null
    }
  ],
  "procedures": [
    "Emergency lower segment caesarean section"
  ],
  "line_items": [
    {
      "description": "ऑपरेशन पैकेज (LSCS)",
      "category": "procedure",
      "quantity": null,
      "amount": 35000
    },
    {
      "description": "कमरा किराया",
      "category": "room",
      "quantity": 4,
      "amount": 6000
    },
    {
      "description": "दवाइयाँ व सामग्री",
      "category": "pharmacy",
      "quantity": null,
      "amount": 5450
    },
    {
      "description": "नवजात शिशु देखभाल",
      "category": "other",
      "quantity": null,
      "amount": 2500
    }
  ],
  "total_amount": 48950,
  "discount": 1950,
  "net_payable": 47000,
  "currency": "INR"
}
```

- [ ] label checked

## t23: mixed / discharge_summary

```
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
```

```json
{
  "document_type": "discharge_summary",
  "language": "mixed",
  "patient": {
    "name": "Shyam Sundar Mahto",
    "age": 56,
    "gender": "male"
  },
  "hospital": {
    "name": "Ranchi Heart Centre",
    "city": "Ranchi"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": "2026-09-07",
  "discharge_date": "2026-09-09",
  "diagnoses": [
    {
      "description": "Unstable angina",
      "icd10": "I20.0"
    },
    {
      "description": "Hypertension",
      "icd10": "I10"
    }
  ],
  "procedures": [
    "Coronary angiography via right radial route"
  ],
  "line_items": [],
  "total_amount": null,
  "discount": null,
  "net_payable": null,
  "currency": "INR"
}
```

- [ ] label checked

## t24: hinglish / hospital_bill

```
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
```

```json
{
  "document_type": "hospital_bill",
  "language": "hinglish",
  "patient": {
    "name": "Harleen Kaur Sandhu",
    "age": 41,
    "gender": "female"
  },
  "hospital": {
    "name": "Guru Kirpa Hospital",
    "city": "Ludhiana"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": "2026-10-26",
  "discharge_date": "2026-10-28",
  "diagnoses": [
    {
      "description": "Acute gastroenteritis with dehydration",
      "icd10": null
    }
  ],
  "procedures": [],
  "line_items": [
    {
      "description": "Kamra",
      "category": "room",
      "quantity": 2,
      "amount": 3600
    },
    {
      "description": "Doctor fees",
      "category": "consultation",
      "quantity": null,
      "amount": 1500
    },
    {
      "description": "Dawaiyan / IV drip",
      "category": "pharmacy",
      "quantity": null,
      "amount": 2950
    },
    {
      "description": "Test (CBC, KFT, stool)",
      "category": "investigation",
      "quantity": null,
      "amount": 1100
    }
  ],
  "total_amount": 9150,
  "discount": null,
  "net_payable": 9150,
  "currency": "INR"
}
```

- [ ] label checked

## t25: hinglish / discharge_summary

```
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
```

```json
{
  "document_type": "discharge_summary",
  "language": "hinglish",
  "patient": {
    "name": "Rohit Tyagi",
    "age": 24,
    "gender": "male"
  },
  "hospital": {
    "name": "Krishna Life Hospital",
    "city": "Meerut"
  },
  "policy_number": "BRH/IND/2026/551207",
  "claim_number": null,
  "admission_date": "2026-11-02",
  "discharge_date": "2026-11-06",
  "diagnoses": [
    {
      "description": "Dengue fever with thrombocytopenia",
      "icd10": null
    }
  ],
  "procedures": [],
  "line_items": [],
  "total_amount": null,
  "discount": null,
  "net_payable": null,
  "currency": "INR"
}
```

- [ ] label checked

## t26: hinglish / pharmacy_bill

```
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
```

```json
{
  "document_type": "pharmacy_bill",
  "language": "hinglish",
  "patient": {
    "name": "Kamlesh Shukla",
    "age": 66,
    "gender": null
  },
  "hospital": {
    "name": "Shukla Medical Agency",
    "city": "Kanpur"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": null,
  "discharge_date": null,
  "diagnoses": [],
  "procedures": [],
  "line_items": [
    {
      "description": "Tab Amlodipine 5mg",
      "category": "pharmacy",
      "quantity": 30,
      "amount": 96
    },
    {
      "description": "Tab Telmisartan 40",
      "category": "pharmacy",
      "quantity": 30,
      "amount": 210
    },
    {
      "description": "Syp Lactulose 200ml",
      "category": "pharmacy",
      "quantity": 1,
      "amount": 185
    }
  ],
  "total_amount": 491,
  "discount": null,
  "net_payable": 491,
  "currency": "INR"
}
```

- [ ] label checked

## t27: hinglish / claim_form

```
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
```

```json
{
  "document_type": "claim_form",
  "language": "hinglish",
  "patient": {
    "name": "Gurdial Singh Bajwa",
    "age": 71,
    "gender": "male"
  },
  "hospital": {
    "name": "Amrit Netralaya",
    "city": "Amritsar"
  },
  "policy_number": "SGI/SR/2026/310045",
  "claim_number": "RMB-26-0094451",
  "admission_date": "2026-09-19",
  "discharge_date": "2026-09-19",
  "diagnoses": [
    {
      "description": "Mature cataract, left eye",
      "icd10": "H25.9"
    }
  ],
  "procedures": [
    "Phacoemulsification with IOL, left eye"
  ],
  "line_items": [
    {
      "description": "Surgery package",
      "category": "procedure",
      "quantity": null,
      "amount": 28000
    },
    {
      "description": "Lens (IOL)",
      "category": "consumables",
      "quantity": null,
      "amount": 12000
    },
    {
      "description": "Dawaiyan",
      "category": "pharmacy",
      "quantity": null,
      "amount": 1450
    },
    {
      "description": "Pre-op test",
      "category": "investigation",
      "quantity": null,
      "amount": 950
    }
  ],
  "total_amount": 42400,
  "discount": null,
  "net_payable": null,
  "currency": "INR"
}
```

- [ ] label checked

## t28: hinglish / lab_report

```
PINNACLE DIAGNOSTICS
Sector 18, Noida
Patient: Shalini Arora          F / 35          Sample date: 12/11/2026
THYROID PROFILE
  TSH        9.8   uIU/mL    (0.4 - 4.5)    HIGH
  Free T4    0.7   ng/dL     (0.8 - 1.8)    LOW
Remarks: Report ke hisaab se hypothyroidism ki sambhavna hai. Doctor se
consult karein. Agla test 6 hafte baad karayein.
Charges: Thyroid profile Rs 650 (paid online)
```

```json
{
  "document_type": "lab_report",
  "language": "hinglish",
  "patient": {
    "name": "Shalini Arora",
    "age": 35,
    "gender": "female"
  },
  "hospital": {
    "name": "Pinnacle Diagnostics",
    "city": "Noida"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": null,
  "discharge_date": null,
  "diagnoses": [
    {
      "description": "Probable hypothyroidism",
      "icd10": null
    }
  ],
  "procedures": [],
  "line_items": [
    {
      "description": "Thyroid profile",
      "category": "investigation",
      "quantity": null,
      "amount": 650
    }
  ],
  "total_amount": 650,
  "discount": null,
  "net_payable": 650,
  "currency": "INR"
}
```

- [ ] label checked

## t29: hinglish / hospital_bill

```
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
```

```json
{
  "document_type": "hospital_bill",
  "language": "hinglish",
  "patient": {
    "name": "Prakash Choudhary",
    "age": 38,
    "gender": "male"
  },
  "hospital": {
    "name": "Marudhar Kidney Hospital",
    "city": "Jodhpur"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": "2026-10-14",
  "discharge_date": "2026-10-18",
  "diagnoses": [
    {
      "description": "Left renal calculus",
      "icd10": "N20.0"
    }
  ],
  "procedures": [
    "Percutaneous nephrolithotomy (PCNL), left"
  ],
  "line_items": [
    {
      "description": "Package PCNL",
      "category": "procedure",
      "quantity": null,
      "amount": 65000
    },
    {
      "description": "Room upgrade difference",
      "category": "room",
      "quantity": 2,
      "amount": 4000
    },
    {
      "description": "Extra dawaiyan",
      "category": "pharmacy",
      "quantity": null,
      "amount": 3280
    }
  ],
  "total_amount": 72280,
  "discount": 2280,
  "net_payable": 70000,
  "currency": "INR"
}
```

- [ ] label checked

## t30: hinglish / other

```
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
```

```json
{
  "document_type": "other",
  "language": "hinglish",
  "patient": {
    "name": "Sanjay Kadam",
    "age": 49,
    "gender": "male"
  },
  "hospital": {
    "name": "Dr. Nilesh Joshi Clinic",
    "city": "Mumbai"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": null,
  "discharge_date": null,
  "diagnoses": [
    {
      "description": "Hypertension, newly diagnosed",
      "icd10": null
    }
  ],
  "procedures": [],
  "line_items": [
    {
      "description": "Fees",
      "category": "consultation",
      "quantity": null,
      "amount": 500
    }
  ],
  "total_amount": 500,
  "discount": null,
  "net_payable": 500,
  "currency": "INR"
}
```

- [ ] label checked
