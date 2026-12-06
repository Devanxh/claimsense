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
      "description": "Probable dengue fever with thrombocytopenia",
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
      "description": "Medicine (as per bill attached)",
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
      "description": "Package - URSL (incl. room 2 days, OT, surgeon, anaesthesia)",
      "category": "procedure",
      "quantity": null,
      "amount": 55000
    },
    {
      "description": "DJ Stent",
      "category": "consumables",
      "quantity": null,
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

- [ ] label checked (agent pre-checked; awaiting your review)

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

- [ ] label checked (agent pre-checked; awaiting your review)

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

- [ ] label checked (agent pre-checked; awaiting your review)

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

- [ ] label checked (agent pre-checked; awaiting your review)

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
      "category": "other",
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

- [ ] label checked (agent pre-checked; awaiting your review)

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

- [ ] label checked (agent pre-checked; awaiting your review)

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

- [ ] label checked (agent pre-checked; awaiting your review)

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

- [ ] label checked (agent pre-checked; awaiting your review)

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

- [ ] label checked (agent pre-checked; awaiting your review)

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

- [ ] label checked (agent pre-checked; awaiting your review)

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

- [ ] label checked (agent pre-checked; awaiting your review)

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

- [ ] label checked (agent pre-checked; awaiting your review)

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

- [ ] label checked (agent pre-checked; awaiting your review)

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

- [ ] label checked (agent pre-checked; awaiting your review)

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

- [ ] label checked (agent pre-checked; awaiting your review)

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

- [ ] label checked (agent pre-checked; awaiting your review)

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

- [ ] label checked (agent pre-checked; awaiting your review)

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

- [ ] label checked (agent pre-checked; awaiting your review)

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

- [ ] label checked (agent pre-checked; awaiting your review)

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

- [ ] label checked (agent pre-checked; awaiting your review)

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

- [ ] label checked (agent pre-checked; awaiting your review)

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

- [ ] label checked (agent pre-checked; awaiting your review)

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

- [ ] label checked (agent pre-checked; awaiting your review)

## t31: en / hospital_bill

```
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
```

```json
{
  "document_type": "hospital_bill",
  "language": "en",
  "patient": {
    "name": "Arnav Kulkarni",
    "age": 1,
    "gender": "male"
  },
  "hospital": {
    "name": "Deccan Gymkhana Children's Clinic & Nursing Home",
    "city": "Pune"
  },
  "policy_number": "FMG-2026-778120",
  "claim_number": null,
  "admission_date": "2026-11-21",
  "discharge_date": "2026-11-24",
  "diagnoses": [
    {
      "description": "Acute bronchiolitis",
      "icd10": "J21.9"
    }
  ],
  "procedures": [],
  "line_items": [
    {
      "description": "Room charges",
      "category": "room",
      "quantity": 3,
      "amount": 7200
    },
    {
      "description": "Nebulisation",
      "category": "other",
      "quantity": 6,
      "amount": 900
    },
    {
      "description": "Paediatrician visits",
      "category": "consultation",
      "quantity": 3,
      "amount": 1800
    },
    {
      "description": "Medicines",
      "category": "pharmacy",
      "quantity": null,
      "amount": 2145.75
    },
    {
      "description": "Lab & X-ray (CBC, CRP, CXR)",
      "category": "investigation",
      "quantity": null,
      "amount": 1650
    }
  ],
  "total_amount": 13695.75,
  "discount": null,
  "net_payable": 13695,
  "currency": "INR"
}
```

- [ ] label checked (agent pre-checked; awaiting your review)

## t32: en / discharge_summary

```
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
```

```json
{
  "document_type": "discharge_summary",
  "language": "en",
  "patient": {
    "name": "Sujata Bhattacharjee",
    "age": 57,
    "gender": "female"
  },
  "hospital": {
    "name": "Hooghly Kidney Care Centre",
    "city": "Kolkata"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": "2026-08-05",
  "discharge_date": "2026-08-11",
  "diagnoses": [
    {
      "description": "Chronic kidney disease stage 5",
      "icd10": "N18.5"
    },
    {
      "description": "Hypertension",
      "icd10": "I10"
    }
  ],
  "procedures": [
    "Insertion of right internal jugular temporary dialysis catheter",
    "Creation of left radiocephalic AV fistula"
  ],
  "line_items": [],
  "total_amount": null,
  "discount": null,
  "net_payable": null,
  "currency": "INR"
}
```

- [ ] label checked (agent pre-checked; awaiting your review)

## t33: en / claim_form

```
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
```

```json
{
  "document_type": "claim_form",
  "language": "en",
  "patient": {
    "name": "Revanasiddappa H.",
    "age": 66,
    "gender": "male"
  },
  "hospital": {
    "name": "Chamundi Ortho Hospital",
    "city": "Mysuru"
  },
  "policy_number": "SGI/SNR/2026/118734",
  "claim_number": "RMB-26-0103388",
  "admission_date": "2026-06-02",
  "discharge_date": "2026-06-07",
  "diagnoses": [
    {
      "description": "Primary osteoarthritis, right knee",
      "icd10": "M17.1"
    }
  ],
  "procedures": [
    "Right total knee replacement"
  ],
  "line_items": [
    {
      "description": "Room & nursing",
      "category": "room",
      "quantity": null,
      "amount": 22500
    },
    {
      "description": "Surgeon & anaesthetist",
      "category": "procedure",
      "quantity": null,
      "amount": 60000
    },
    {
      "description": "OT charges",
      "category": "procedure",
      "quantity": null,
      "amount": 18000
    },
    {
      "description": "Implant (knee prosthesis)",
      "category": "consumables",
      "quantity": null,
      "amount": 115000
    },
    {
      "description": "Medicines",
      "category": "pharmacy",
      "quantity": null,
      "amount": 14350
    },
    {
      "description": "Physiotherapy",
      "category": "other",
      "quantity": null,
      "amount": 4500
    },
    {
      "description": "Investigations",
      "category": "investigation",
      "quantity": null,
      "amount": 7650
    }
  ],
  "total_amount": 242000,
  "discount": null,
  "net_payable": null,
  "currency": "INR"
}
```

- [ ] label checked (agent pre-checked; awaiting your review)

## t34: en / pharmacy_bill

```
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
```

```json
{
  "document_type": "pharmacy_bill",
  "language": "en",
  "patient": {
    "name": "Syeda Farheen",
    "age": null,
    "gender": null
  },
  "hospital": {
    "name": "Charminar Health Pharmacy",
    "city": "Hyderabad"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": null,
  "discharge_date": null,
  "diagnoses": [],
  "procedures": [],
  "line_items": [
    {
      "description": "Tab Levothyroxine 50mcg",
      "category": "pharmacy",
      "quantity": 100,
      "amount": 165
    },
    {
      "description": "Tab Calcium + D3",
      "category": "pharmacy",
      "quantity": 30,
      "amount": 240
    },
    {
      "description": "Inj Methylcobalamin (5 amp)",
      "category": "pharmacy",
      "quantity": 1,
      "amount": 410
    }
  ],
  "total_amount": 815,
  "discount": 40.75,
  "net_payable": 774.25,
  "currency": "INR"
}
```

- [ ] label checked (agent pre-checked; awaiting your review)

## t35: en / lab_report

```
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
```

```json
{
  "document_type": "lab_report",
  "language": "en",
  "patient": {
    "name": "Kanwaljeet Sidhu",
    "age": 58,
    "gender": "male"
  },
  "hospital": {
    "name": "Sukhna Diagnostics",
    "city": "Chandigarh"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": null,
  "discharge_date": null,
  "diagnoses": [
    {
      "description": "Poorly controlled diabetes mellitus",
      "icd10": null
    },
    {
      "description": "Dyslipidaemia",
      "icd10": null
    }
  ],
  "procedures": [],
  "line_items": [
    {
      "description": "HbA1c",
      "category": "investigation",
      "quantity": null,
      "amount": 550
    },
    {
      "description": "FBS",
      "category": "investigation",
      "quantity": null,
      "amount": 80
    },
    {
      "description": "Lipid profile",
      "category": "investigation",
      "quantity": null,
      "amount": 450
    }
  ],
  "total_amount": 1080,
  "discount": null,
  "net_payable": 1080,
  "currency": "INR"
}
```

- [ ] label checked (agent pre-checked; awaiting your review)

## t36: en / hospital_bill

```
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
```

```json
{
  "document_type": "hospital_bill",
  "language": "en",
  "patient": {
    "name": "Aditya Malhotra",
    "age": 31,
    "gender": "male"
  },
  "hospital": {
    "name": "Shalimar Bagh Multispecialty Hospital",
    "city": "Delhi"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": "2026-11-14",
  "discharge_date": "2026-11-19",
  "diagnoses": [
    {
      "description": "Acute pancreatitis",
      "icd10": "K85.9"
    }
  ],
  "procedures": [],
  "line_items": [
    {
      "description": "Room (single, 5 days)",
      "category": "room",
      "quantity": 5,
      "amount": 25000
    },
    {
      "description": "Consultation",
      "category": "consultation",
      "quantity": null,
      "amount": 6000
    },
    {
      "description": "Medicines & IV fluids",
      "category": "pharmacy",
      "quantity": null,
      "amount": 14600
    },
    {
      "description": "Investigations (CECT abdomen, amylase, lipase)",
      "category": "investigation",
      "quantity": null,
      "amount": 12800
    },
    {
      "description": "Nursing",
      "category": "other",
      "quantity": null,
      "amount": 3000
    }
  ],
  "total_amount": 61400,
  "discount": 1400,
  "net_payable": 60000,
  "currency": "INR"
}
```

- [ ] label checked (agent pre-checked; awaiting your review)

## t37: en / discharge_summary

```
MANDOVI DISTRICT HOSPITAL, PANAJI (GOA)
DISCHARGE CARD                               Reg. No. MDH/26/9310
Name: Savio Fernandes      Age: 44    Sex: M
Date of admission: 27-08-2026     Date of discharge: 30-08-2026
Diagnosis: Snake bite (viper) with local cellulitis and coagulopathy - T63.0
Treatment: Anti-snake venom 10 vials, IV antibiotics, limb elevation.
  20-min WBCT normalised on day 2.
Condition on discharge: Stable, swelling reduced.
Advice: Limb elevation, Tab Amoxiclav x 5 days, review in 3 days.
```

```json
{
  "document_type": "discharge_summary",
  "language": "en",
  "patient": {
    "name": "Savio Fernandes",
    "age": 44,
    "gender": "male"
  },
  "hospital": {
    "name": "Mandovi District Hospital",
    "city": "Panaji"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": "2026-08-27",
  "discharge_date": "2026-08-30",
  "diagnoses": [
    {
      "description": "Snake bite (viper) with local cellulitis and coagulopathy",
      "icd10": "T63.0"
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

- [ ] label checked (agent pre-checked; awaiting your review)

## t38: en / other

```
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
```

```json
{
  "document_type": "other",
  "language": "en",
  "patient": {
    "name": "Rajendra Pal Sr.",
    "age": null,
    "gender": null
  },
  "hospital": {
    "name": "Swift Ambulance Services",
    "city": "Lucknow"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": null,
  "discharge_date": null,
  "diagnoses": [],
  "procedures": [],
  "line_items": [
    {
      "description": "Ambulance (ALS) 18 km",
      "category": "other",
      "quantity": null,
      "amount": 2700
    },
    {
      "description": "Oxygen",
      "category": "consumables",
      "quantity": null,
      "amount": 500
    }
  ],
  "total_amount": 3200,
  "discount": null,
  "net_payable": 3200,
  "currency": "INR"
}
```

- [ ] label checked (agent pre-checked; awaiting your review)

## t39: en / claim_form

```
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
```

```json
{
  "document_type": "claim_form",
  "language": "en",
  "patient": {
    "name": "Divya Ramasamy",
    "age": 27,
    "gender": "female"
  },
  "hospital": {
    "name": "Kovai Maternity & Women's Hospital",
    "city": "Coimbatore"
  },
  "policy_number": "BRH/GRP/2026/009871",
  "claim_number": "CL-CBE-26-4410",
  "admission_date": "2026-10-09",
  "discharge_date": "2026-10-11",
  "diagnoses": [
    {
      "description": "Term pregnancy, single live birth",
      "icd10": "O80"
    }
  ],
  "procedures": [
    "Normal vaginal delivery with episiotomy"
  ],
  "line_items": [
    {
      "description": "Delivery package",
      "category": "procedure",
      "quantity": null,
      "amount": 30000
    },
    {
      "description": "Room upgrade",
      "category": "room",
      "quantity": null,
      "amount": 3000
    },
    {
      "description": "Pharmacy",
      "category": "pharmacy",
      "quantity": null,
      "amount": 2250
    },
    {
      "description": "Baby care",
      "category": "other",
      "quantity": null,
      "amount": 1800
    }
  ],
  "total_amount": 37050,
  "discount": null,
  "net_payable": null,
  "currency": "INR"
}
```

- [ ] label checked (agent pre-checked; awaiting your review)

## t40: en / discharge_summary

```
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
```

```json
{
  "document_type": "discharge_summary",
  "language": "en",
  "patient": {
    "name": "Pradeep Mohanty",
    "age": 36,
    "gender": "male"
  },
  "hospital": {
    "name": "Kalinga Neuro & Trauma Centre",
    "city": "Bhubaneswar"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": "2026-10-16",
  "discharge_date": "2026-10-22",
  "diagnoses": [
    {
      "description": "Mild traumatic brain injury with right frontal contusion",
      "icd10": null
    },
    {
      "description": "Fracture of right clavicle",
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

- [ ] label checked (agent pre-checked; awaiting your review)

## t41: hi / hospital_bill

```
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
```

```json
{
  "document_type": "hospital_bill",
  "language": "hi",
  "patient": {
    "name": "शकुंतला देवी",
    "age": 72,
    "gender": "female"
  },
  "hospital": {
    "name": "अवध जीवन चिकित्सालय",
    "city": "लखनऊ"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": "2026-10-01",
  "discharge_date": "2026-10-06",
  "diagnoses": [
    {
      "description": "Pneumonia",
      "icd10": null
    }
  ],
  "procedures": [],
  "line_items": [
    {
      "description": "कमरा किराया",
      "category": "room",
      "quantity": 5,
      "amount": 7500
    },
    {
      "description": "डॉक्टर विज़िट",
      "category": "consultation",
      "quantity": null,
      "amount": 3000
    },
    {
      "description": "दवाइयाँ व इंजेक्शन",
      "category": "pharmacy",
      "quantity": null,
      "amount": 8240
    },
    {
      "description": "एक्स-रे व खून की जाँच",
      "category": "investigation",
      "quantity": null,
      "amount": 2160
    },
    {
      "description": "ऑक्सीजन",
      "category": "consumables",
      "quantity": null,
      "amount": 1500
    }
  ],
  "total_amount": 22400,
  "discount": 400,
  "net_payable": 22000,
  "currency": "INR"
}
```

- [ ] label checked (agent pre-checked; awaiting your review)

## t42: hi / discharge_summary

```
भोज बाल चिकित्सालय, भोपाल
डिस्चार्ज सारांश
बच्चे का नाम: आरव ठाकुर        उम्र: 9 वर्ष        लिंग: पुरुष
भर्ती: 12 अक्टूबर 2026            छुट्टी: 17 अक्टूबर 2026
निदान: हेपेटाइटिस ए (पीलिया)
विवरण: बच्चे को 5 दिन से बुखार, उल्टी और आँखें पीली थीं। बिलीरुबिन 6.8, SGPT 912।
IV fluids और सहायक उपचार दिया गया। भूख में सुधार।
सलाह: उबला पानी पिएँ, तला-भुना न खाएँ, 1 हफ्ते बाद LFT दोबारा कराएँ।
```

```json
{
  "document_type": "discharge_summary",
  "language": "hi",
  "patient": {
    "name": "आरव ठाकुर",
    "age": 9,
    "gender": "male"
  },
  "hospital": {
    "name": "भोज बाल चिकित्सालय",
    "city": "भोपाल"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": "2026-10-12",
  "discharge_date": "2026-10-17",
  "diagnoses": [
    {
      "description": "Hepatitis A (jaundice)",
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

- [ ] label checked (agent pre-checked; awaiting your review)

## t43: hi / pharmacy_bill

```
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
```

```json
{
  "document_type": "pharmacy_bill",
  "language": "hi",
  "patient": {
    "name": "कमला मीणा",
    "age": null,
    "gender": null
  },
  "hospital": {
    "name": "श्री श्याम मेडिकल स्टोर",
    "city": "जयपुर"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": null,
  "discharge_date": null,
  "diagnoses": [],
  "procedures": [],
  "line_items": [
    {
      "description": "अमॉक्सिसिलिन 500 कैप्सूल",
      "category": "pharmacy",
      "quantity": 15,
      "amount": 105
    },
    {
      "description": "पैंटोप्राज़ोल 40 गोली",
      "category": "pharmacy",
      "quantity": 15,
      "amount": 97.5
    },
    {
      "description": "खाँसी की सिरप 100ml",
      "category": "pharmacy",
      "quantity": 1,
      "amount": 115
    }
  ],
  "total_amount": 317.5,
  "discount": 17.5,
  "net_payable": 300,
  "currency": "INR"
}
```

- [ ] label checked (agent pre-checked; awaiting your review)

## t44: hi / claim_form

```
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
```

```json
{
  "document_type": "claim_form",
  "language": "hi",
  "patient": {
    "name": "विनोद सिंह",
    "age": 45,
    "gender": "male"
  },
  "hospital": {
    "name": "पाटलिपुत्र सर्जिकल हॉस्पिटल",
    "city": "पटना"
  },
  "policy_number": "BRH/IND/2026/662091",
  "claim_number": "CLM-PAT-261190",
  "admission_date": "2026-09-03",
  "discharge_date": "2026-09-05",
  "diagnoses": [
    {
      "description": "Right inguinal hernia",
      "icd10": "K40.9"
    }
  ],
  "procedures": [
    "Laparoscopic inguinal hernia repair (TEP) with mesh"
  ],
  "line_items": [
    {
      "description": "कमरा",
      "category": "room",
      "quantity": null,
      "amount": 6000
    },
    {
      "description": "सर्जन शुल्क",
      "category": "procedure",
      "quantity": null,
      "amount": 30000
    },
    {
      "description": "ओटी",
      "category": "procedure",
      "quantity": null,
      "amount": 10000
    },
    {
      "description": "मेश",
      "category": "consumables",
      "quantity": null,
      "amount": 8500
    },
    {
      "description": "दवाइयाँ",
      "category": "pharmacy",
      "quantity": null,
      "amount": 4200
    },
    {
      "description": "जाँच",
      "category": "investigation",
      "quantity": null,
      "amount": 2300
    }
  ],
  "total_amount": 61000,
  "discount": null,
  "net_payable": null,
  "currency": "INR"
}
```

- [ ] label checked (agent pre-checked; awaiting your review)

## t45: hi / lab_report

```
काशी पैथ लैब, वाराणसी
रोगी: श्रीमती गीता पाण्डेय       उम्र: 49 वर्ष       लिंग: महिला
दिनांक: 07/11/2026
जाँच                       परिणाम          सामान्य सीमा
यूरिया                       78 mg/dL        15 - 40
क्रिएटिनिन                   2.4 mg/dL       0.6 - 1.2
पेशाब में पस सेल्स            25-30 /hpf      0 - 5
राय: मूत्र मार्ग संक्रमण (UTI) तथा गुर्दे की कार्यक्षमता में कमी। डॉक्टर से परामर्श लें।
शुल्क: KFT ₹600, Urine R/M ₹150, Urine culture ₹700, कुल ₹1450
```

```json
{
  "document_type": "lab_report",
  "language": "hi",
  "patient": {
    "name": "गीता पाण्डेय",
    "age": 49,
    "gender": "female"
  },
  "hospital": {
    "name": "काशी पैथ लैब",
    "city": "वाराणसी"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": null,
  "discharge_date": null,
  "diagnoses": [
    {
      "description": "Urinary tract infection",
      "icd10": null
    },
    {
      "description": "Impaired kidney function",
      "icd10": null
    }
  ],
  "procedures": [],
  "line_items": [
    {
      "description": "KFT",
      "category": "investigation",
      "quantity": null,
      "amount": 600
    },
    {
      "description": "Urine R/M",
      "category": "investigation",
      "quantity": null,
      "amount": 150
    },
    {
      "description": "Urine culture",
      "category": "investigation",
      "quantity": null,
      "amount": 700
    }
  ],
  "total_amount": 1450,
  "discount": null,
  "net_payable": 1450,
  "currency": "INR"
}
```

- [ ] label checked (agent pre-checked; awaiting your review)

## t46: hi / discharge_summary

```
नर्मदा केयर हॉस्पिटल, जबलपुर
डिस्चार्ज सारांश
नाम: कु. रश्मि पटेल         उम्र: 19 वर्ष         लिंग: स्त्री
पॉलिसी नं.: NRM/26/4471028
भर्ती: 22-09-2026            छुट्टी: 27-09-2026
निदान: डेंगू हेमरेजिक बुखार
उपचार: IV fluids, 2 यूनिट प्लेटलेट चढ़ाई गई। प्लेटलेट 18,000 से बढ़कर 1,05,000।
सलाह: खूब पानी पिएँ, 3 दिन बाद CBC कराएँ, खून आने पर तुरंत आएँ।
```

```json
{
  "document_type": "discharge_summary",
  "language": "hi",
  "patient": {
    "name": "रश्मि पटेल",
    "age": 19,
    "gender": "female"
  },
  "hospital": {
    "name": "नर्मदा केयर हॉस्पिटल",
    "city": "जबलपुर"
  },
  "policy_number": "NRM/26/4471028",
  "claim_number": null,
  "admission_date": "2026-09-22",
  "discharge_date": "2026-09-27",
  "diagnoses": [
    {
      "description": "Dengue haemorrhagic fever",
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

- [ ] label checked (agent pre-checked; awaiting your review)

## t47: hi / hospital_bill

```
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
```

```json
{
  "document_type": "hospital_bill",
  "language": "hi",
  "patient": {
    "name": "रामआसरे यादव",
    "age": 69,
    "gender": "male"
  },
  "hospital": {
    "name": "संगम नेत्र चिकित्सालय",
    "city": "प्रयागराज"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": "2026-08-14",
  "discharge_date": "2026-08-14",
  "diagnoses": [
    {
      "description": "Cataract, left eye",
      "icd10": null
    }
  ],
  "procedures": [
    "Phacoemulsification with IOL, left eye"
  ],
  "line_items": [
    {
      "description": "ऑपरेशन पैकेज",
      "category": "procedure",
      "quantity": null,
      "amount": 18000
    },
    {
      "description": "लेंस (IOL)",
      "category": "consumables",
      "quantity": null,
      "amount": 9500
    },
    {
      "description": "दवाइयाँ",
      "category": "pharmacy",
      "quantity": null,
      "amount": 850
    }
  ],
  "total_amount": 28350,
  "discount": null,
  "net_payable": 28350,
  "currency": "INR"
}
```

- [ ] label checked (agent pre-checked; awaiting your review)

## t48: hi / other

```
डॉ. सुधा अग्रवाल क्लिनिक
होली गेट, मथुरा
ओपीडी पर्ची                           दिनांक: 28/11/2026
रोगी: राधा शर्मा          उम्र: 33          लिंग: महिला
शिकायत: 1 हफ्ते से पेट में जलन और खट्टी डकार
निदान: एसिडिटी (Gastritis)
दवा: Tab Pantoprazole 40 सुबह खाली पेट x 14 दिन
सलाह: मिर्च-मसाला कम, समय पर भोजन।
फीस: ₹400 प्राप्त
```

```json
{
  "document_type": "other",
  "language": "hi",
  "patient": {
    "name": "राधा शर्मा",
    "age": 33,
    "gender": "female"
  },
  "hospital": {
    "name": "डॉ. सुधा अग्रवाल क्लिनिक",
    "city": "मथुरा"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": null,
  "discharge_date": null,
  "diagnoses": [
    {
      "description": "Gastritis",
      "icd10": null
    }
  ],
  "procedures": [],
  "line_items": [
    {
      "description": "फीस",
      "category": "consultation",
      "quantity": null,
      "amount": 400
    }
  ],
  "total_amount": 400,
  "discount": null,
  "net_payable": 400,
  "currency": "INR"
}
```

- [ ] label checked (agent pre-checked; awaiting your review)

## t49: hi / discharge_summary

```
महानदी अस्पताल, रायपुर
डिस्चार्ज सारांश
नाम: सुरेश नेताम          उम्र: ४१ वर्ष          लिंग: पुरुष
भर्ती: १०/११/२०२६           छुट्टी: १४/११/२०२६
निदान: फाल्सीपेरम मलेरिया
उपचार: Inj. Artesunate ३ दिन, फिर ACT गोलियाँ। बुखार तीसरे दिन उतरा।
सलाह: दवा का कोर्स पूरा करें, मच्छरदानी का प्रयोग करें।
```

```json
{
  "document_type": "discharge_summary",
  "language": "hi",
  "patient": {
    "name": "सुरेश नेताम",
    "age": 41,
    "gender": "male"
  },
  "hospital": {
    "name": "महानदी अस्पताल",
    "city": "रायपुर"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": "2026-11-10",
  "discharge_date": "2026-11-14",
  "diagnoses": [
    {
      "description": "Falciparum malaria",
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

- [ ] label checked (agent pre-checked; awaiting your review)

## t50: hi / hospital_bill

```
हिमालय सेवा क्लिनिक, ऋषिकेश
बिल
रोगी: मोहन बिष्ट          आयु: ५४          लिंग: पुरुष
भर्ती: २०/१०/२०२६          छुट्टी: २२/१०/२०२६
निदान: तीव्र दस्त (Acute diarrhoea)
बेड चार्ज (२ दिन)                     १,६००
डॉक्टर फीस                             ८००
ड्रिप व दवाइयाँ                       २,३५०
कुल                                  ४,७५०
```

```json
{
  "document_type": "hospital_bill",
  "language": "hi",
  "patient": {
    "name": "मोहन बिष्ट",
    "age": 54,
    "gender": "male"
  },
  "hospital": {
    "name": "हिमालय सेवा क्लिनिक",
    "city": "ऋषिकेश"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": "2026-10-20",
  "discharge_date": "2026-10-22",
  "diagnoses": [
    {
      "description": "Acute diarrhoea",
      "icd10": null
    }
  ],
  "procedures": [],
  "line_items": [
    {
      "description": "बेड चार्ज",
      "category": "room",
      "quantity": 2,
      "amount": 1600
    },
    {
      "description": "डॉक्टर फीस",
      "category": "consultation",
      "quantity": null,
      "amount": 800
    },
    {
      "description": "ड्रिप व दवाइयाँ",
      "category": "pharmacy",
      "quantity": null,
      "amount": 2350
    }
  ],
  "total_amount": 4750,
  "discount": null,
  "net_payable": 4750,
  "currency": "INR"
}
```

- [ ] label checked (agent pre-checked; awaiting your review)

## t51: hinglish / hospital_bill

```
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
```

```json
{
  "document_type": "hospital_bill",
  "language": "hinglish",
  "patient": {
    "name": "Nitin Joshi",
    "age": 29,
    "gender": "male"
  },
  "hospital": {
    "name": "Ahilya Chest Hospital",
    "city": "Indore"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": "2026-12-02",
  "discharge_date": "2026-12-04",
  "diagnoses": [
    {
      "description": "Acute exacerbation of bronchial asthma",
      "icd10": null
    }
  ],
  "procedures": [],
  "line_items": [
    {
      "description": "Room",
      "category": "room",
      "quantity": 2,
      "amount": 3000
    },
    {
      "description": "Nebulization",
      "category": "other",
      "quantity": null,
      "amount": 1200
    },
    {
      "description": "Doctor visit",
      "category": "consultation",
      "quantity": null,
      "amount": 1600
    },
    {
      "description": "Dawaiyan",
      "category": "pharmacy",
      "quantity": null,
      "amount": 2700
    }
  ],
  "total_amount": 8500,
  "discount": null,
  "net_payable": 8500,
  "currency": "INR"
}
```

- [ ] label checked (agent pre-checked; awaiting your review)

## t52: hinglish / discharge_summary

```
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
```

```json
{
  "document_type": "discharge_summary",
  "language": "hinglish",
  "patient": {
    "name": "Meenakshi Yadav",
    "age": 47,
    "gender": "female"
  },
  "hospital": {
    "name": "Aravali Surgical Hospital",
    "city": "Gurugram"
  },
  "policy_number": "SGI/HL/2026/0099123",
  "claim_number": null,
  "admission_date": "2026-09-20",
  "discharge_date": "2026-09-22",
  "diagnoses": [
    {
      "description": "Cholelithiasis with chronic cholecystitis",
      "icd10": "K80.1"
    }
  ],
  "procedures": [
    "Laparoscopic cholecystectomy"
  ],
  "line_items": [],
  "total_amount": null,
  "discount": null,
  "net_payable": null,
  "currency": "INR"
}
```

- [ ] label checked (agent pre-checked; awaiting your review)

## t53: hinglish / pharmacy_bill

```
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
```

```json
{
  "document_type": "pharmacy_bill",
  "language": "hinglish",
  "patient": {
    "name": "Mansukhbhai Patel",
    "age": 70,
    "gender": null
  },
  "hospital": {
    "name": "Tapi Medical",
    "city": "Surat"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": null,
  "discharge_date": null,
  "diagnoses": [],
  "procedures": [],
  "line_items": [
    {
      "description": "Tab Metformin 1000",
      "category": "pharmacy",
      "quantity": 60,
      "amount": 120
    },
    {
      "description": "Tab Sitagliptin 50",
      "category": "pharmacy",
      "quantity": 30,
      "amount": 690
    },
    {
      "description": "Tab Rosuvastatin 10",
      "category": "pharmacy",
      "quantity": 30,
      "amount": 255
    }
  ],
  "total_amount": 1065,
  "discount": 65,
  "net_payable": 1000,
  "currency": "INR"
}
```

- [ ] label checked (agent pre-checked; awaiting your review)

## t54: hinglish / claim_form

```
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
```

```json
{
  "document_type": "claim_form",
  "language": "hinglish",
  "patient": {
    "name": "Anwar Hussain",
    "age": 63,
    "gender": "male"
  },
  "hospital": {
    "name": "Gomti Heart Institute",
    "city": "Lucknow"
  },
  "policy_number": "BRH/SNR/2026/220871",
  "claim_number": null,
  "admission_date": "2026-11-29",
  "discharge_date": null,
  "diagnoses": [
    {
      "description": "Triple vessel coronary artery disease",
      "icd10": "I25.1"
    }
  ],
  "procedures": [
    "PTCA with 2 stents"
  ],
  "line_items": [
    {
      "description": "PTCA package",
      "category": "procedure",
      "quantity": null,
      "amount": 180000
    },
    {
      "description": "Stents (2)",
      "category": "consumables",
      "quantity": 2,
      "amount": 70000
    },
    {
      "description": "Room & ICU",
      "category": "room",
      "quantity": null,
      "amount": 25000
    },
    {
      "description": "Medicines",
      "category": "pharmacy",
      "quantity": null,
      "amount": 15000
    }
  ],
  "total_amount": 290000,
  "discount": null,
  "net_payable": null,
  "currency": "INR"
}
```

- [ ] label checked (agent pre-checked; awaiting your review)

## t55: hinglish / lab_report

```
PINK CITY PATH LAB, JAIPUR
Patient: Vikramaditya Shekhawat       M / 40        Date: 30/11/2026
LIVER FUNCTION TEST
  SGPT (ALT)      145   U/L    (< 40)    HIGH
  SGOT (AST)       98   U/L    (< 40)    HIGH
  Bilirubin total  0.9  mg/dL
Remarks: Liver enzymes badhe hue hain, fatty liver ki sambhavna hai. USG abdomen karayein
aur doctor se milein. Sharab se parhez karein.
Charges: LFT Rs 700
```

```json
{
  "document_type": "lab_report",
  "language": "hinglish",
  "patient": {
    "name": "Vikramaditya Shekhawat",
    "age": 40,
    "gender": "male"
  },
  "hospital": {
    "name": "Pink City Path Lab",
    "city": "Jaipur"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": null,
  "discharge_date": null,
  "diagnoses": [
    {
      "description": "Probable fatty liver",
      "icd10": null
    }
  ],
  "procedures": [],
  "line_items": [
    {
      "description": "LFT",
      "category": "investigation",
      "quantity": null,
      "amount": 700
    }
  ],
  "total_amount": 700,
  "discount": null,
  "net_payable": 700,
  "currency": "INR"
}
```

- [ ] label checked (agent pre-checked; awaiting your review)

## t56: hinglish / hospital_bill

```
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
```

```json
{
  "document_type": "hospital_bill",
  "language": "hinglish",
  "patient": {
    "name": "Golu Paswan",
    "age": 12,
    "gender": "male"
  },
  "hospital": {
    "name": "Rajendra Nagar Emergency Hospital",
    "city": "Patna"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": null,
  "discharge_date": null,
  "diagnoses": [
    {
      "description": "Dog bite, category III",
      "icd10": null
    }
  ],
  "procedures": [],
  "line_items": [
    {
      "description": "ARV injection (dose 1)",
      "category": "pharmacy",
      "quantity": null,
      "amount": 450
    },
    {
      "description": "Immunoglobulin (RIG)",
      "category": "pharmacy",
      "quantity": null,
      "amount": 2800
    },
    {
      "description": "Dressing",
      "category": "other",
      "quantity": null,
      "amount": 300
    },
    {
      "description": "Emergency charges",
      "category": "other",
      "quantity": null,
      "amount": 500
    }
  ],
  "total_amount": 4050,
  "discount": null,
  "net_payable": 4050,
  "currency": "INR"
}
```

- [ ] label checked (agent pre-checked; awaiting your review)

## t57: hinglish / discharge_summary

```
VIDARBHA MEDICAL HOSPITAL, NAGPUR
Discharge Summary
Naam: Shankar Uikey        Umar: 52        Purush
Admit: 12/05/2026          Discharge: 15/05/2026
Diagnosis: 1. Heat stroke   2. Acute kidney injury
Mareez dopahar mein khet mein kaam karte hue behosh ho gaye the. Temperature 106 F tha.
Cooling aur IV fluids diye gaye, creatinine 3.1 se 1.2 pe aaya.
Salah: Dhoop mein kaam na karein, paani aur ORS zyada piyein.
```

```json
{
  "document_type": "discharge_summary",
  "language": "hinglish",
  "patient": {
    "name": "Shankar Uikey",
    "age": 52,
    "gender": "male"
  },
  "hospital": {
    "name": "Vidarbha Medical Hospital",
    "city": "Nagpur"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": "2026-05-12",
  "discharge_date": "2026-05-15",
  "diagnoses": [
    {
      "description": "Heat stroke",
      "icd10": null
    },
    {
      "description": "Acute kidney injury",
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

- [ ] label checked (agent pre-checked; awaiting your review)

## t58: hinglish / claim_form

```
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
```

```json
{
  "document_type": "claim_form",
  "language": "hinglish",
  "patient": {
    "name": "Jaspreet Kaur Gill",
    "age": 38,
    "gender": "female"
  },
  "hospital": {
    "name": "Ambala Bone & Joint Clinic",
    "city": "Ambala"
  },
  "policy_number": "NEI/26/HL/91277",
  "claim_number": "RMB-26-0108812",
  "admission_date": "2026-07-07",
  "discharge_date": "2026-07-08",
  "diagnoses": [
    {
      "description": "Distal radius fracture, left wrist",
      "icd10": "S52.5"
    }
  ],
  "procedures": [
    "Closed reduction and K-wire fixation, left wrist"
  ],
  "line_items": [
    {
      "description": "Surgery",
      "category": "procedure",
      "quantity": null,
      "amount": 25000
    },
    {
      "description": "Room",
      "category": "room",
      "quantity": null,
      "amount": 3500
    },
    {
      "description": "Dawaiyan",
      "category": "pharmacy",
      "quantity": null,
      "amount": 1900
    },
    {
      "description": "X-ray",
      "category": "investigation",
      "quantity": null,
      "amount": 1200
    }
  ],
  "total_amount": 31600,
  "discount": null,
  "net_payable": null,
  "currency": "INR"
}
```

- [ ] label checked (agent pre-checked; awaiting your review)

## t59: hinglish / other

```
DR. KAVITA SAXENA CLINIC, KOTA
MEDICAL CERTIFICATE                         Date: 25/11/2026
Certify kiya jata hai ki Mr. Lokesh Meghwal (umar 22, male) ko viral fever hai
aur woh 23/11/2026 se mere ilaj mein hain. Unhe 5 din aaram ki salah di gayi hai.
Woh 28/11/2026 se college ja sakte hain.
Sign & stamp
```

```json
{
  "document_type": "other",
  "language": "hinglish",
  "patient": {
    "name": "Lokesh Meghwal",
    "age": 22,
    "gender": "male"
  },
  "hospital": {
    "name": "Dr. Kavita Saxena Clinic",
    "city": "Kota"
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
  "line_items": [],
  "total_amount": null,
  "discount": null,
  "net_payable": null,
  "currency": "INR"
}
```

- [ ] label checked (agent pre-checked; awaiting your review)

## t60: hinglish / lab_report

```
DADAR DIAGNOSTICS, MUMBAI
Patient: Snehal Pawar       F / 26       Sample: 04/12/2026
  Dengue NS1 antigen ........ POSITIVE
  Dengue IgM ................ Negative
  Platelets ................. 1,32,000 /cumm
History: Mareez ko 2 din se tez bukhar hai aur body pain bhi hai.
Remarks: Dengue ka early stage lagta hai. Platelet roz check karayein, paani zyada piyein.
Charges: NS1 Rs 600, CBC Rs 250, Total Rs 850
```

```json
{
  "document_type": "lab_report",
  "language": "hinglish",
  "patient": {
    "name": "Snehal Pawar",
    "age": 26,
    "gender": "female"
  },
  "hospital": {
    "name": "Dadar Diagnostics",
    "city": "Mumbai"
  },
  "policy_number": null,
  "claim_number": null,
  "admission_date": null,
  "discharge_date": null,
  "diagnoses": [
    {
      "description": "Probable early dengue infection",
      "icd10": null
    }
  ],
  "procedures": [],
  "line_items": [
    {
      "description": "NS1",
      "category": "investigation",
      "quantity": null,
      "amount": 600
    },
    {
      "description": "CBC",
      "category": "investigation",
      "quantity": null,
      "amount": 250
    }
  ],
  "total_amount": 850,
  "discount": null,
  "net_payable": 850,
  "currency": "INR"
}
```

- [ ] label checked (agent pre-checked; awaiting your review)
