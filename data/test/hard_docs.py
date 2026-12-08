#!/usr/bin/env python3
"""Hard held-out test set (h01-h16): realistic layouts, written by hand outside Adaption.

Built from the structure of real public documents (Dec 8):
  - IRDAI standard health claim form, Part A (insured) and Part B (hospital): boxed block letters
    that OCR reads as spaced characters, surname first, DD|MM|YY boxes, tick boxes
  - IRDAI cashless pre-authorisation request (Part C) and TPA pre-auth formats
  - multi-page hospital/pharmacy bills (page headers, page totals, carried forward, GST notes,
    advance / TPA / refund lines), two-column discharge summaries garbled by OCR
Traps the original 60 documents don't have: policyholder vs patient, a past hospitalisation's
diagnosis next to the current one, another insurer's policy number, date disease first detected,
FIR / pre-auth / hospital ID numbers that are not claim numbers, insured's address city vs hospital
city, past surgeries in history, transfusions, referring hospitals, follow-up dates.

Label conventions (same as test_docs.py) plus, for the IRDAI claim form: total_amount = the
"Total" of the treatment expenses claimed (Part A, Details of Claim) or Part B's "Total claimed
amount"; line items = the treatment-expense rows that carry an amount; the lump-sum/cash-benefit
block and the list of enclosed bills are not line items. Past hospitalisations and past surgeries
are not this document's diagnoses or procedures. Hospital city only if the hospital's own address
gives it (not the insured's address or the place of signing).

All people, hospitals, insurers and numbers are fictional.

  python3 data/test/hard_docs.py   -> writes gold_hard.jsonl
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import test_docs as td  # noqa: E402  (reuse add() and its conventions)

td.DOCS.clear()
add = td.add

# ===================== IRDAI CLAIM FORMS (Part A / Part B) =====================

add("h01", "en", "claim_form", """
CLAIM FORM FOR HEALTH INSURANCE POLICIES OF BHARAT RAKSHA HEALTH INSURANCE LTD - PART A
TO BE FILLED IN BY THE INSURED
The issue of this Form is not to be taken as an admission of liability     (To be filled in block letters)
DETAILS OF PRIMARY INSURED:                                                          SECTION A
a) Policy No: B R H / F A M / 2 0 2 6 / 3 3 0 5 7 1        b) Sl. No/ Certificate No: 0 2
c) Company/ TPA ID No: H L T - 0 1 7
d) Name : K U L K A R N I   S H R I D H A R   V A S A N T
          SURNAME             FIRST NAME        MIDDLE NAME
e) Address : 1 4 ,  S U N D A R  N A G A R I ,  K O T H R U D
   City: P U N E            State: M A H A R A S H T R A
   Pin Code: 4 1 1 0 3 8   Phone No: 9 8 2 2 0 4 4 1 7 6
DETAILS OF INSURANCE HISTORY:                                                        SECTION B
a) Currently covered by any other Mediclaim / Health Insurance: [X] Yes [ ] No
b) Date of commencement of first Insurance without break: 0 1 | 0 4 | 1 8
c) If yes, company name: S U R A K S H A  G E N E R A L       Policy No. S G I / G M C / 2 0 2 6 / 7 7 8 1 0 2
Sum Insured (Rs.) 3 0 0 0 0 0   d) Have you been hospitalized in the last four years since inception
of the contract? [X] Yes [ ] No   Date: 0 3 | 2 3
Diagnosis: ACUTE CALCULOUS CHOLECYSTITIS             e) Previously covered by any other Mediclaim: [ ] Yes [X] No
DETAILS OF INSURED PERSON HOSPITALIZED:                                              SECTION C
a) Name: K U L K A R N I   M E D H A   S H R I D H A R
b) Gender: Male [ ] Female [X]   c) Age: years 5 2 months 0 4   d) Date of Birth: 1 1 | 0 6 | 7 4
e) Relationship to Primary insured: Self [ ] Spouse [X] Child [ ] Father [ ] Mother [ ] Other [ ]
f) Occupation: Service [ ] Self Employed [ ] Homemaker [X] Student [ ] Retired [ ]
DETAILS OF HOSPITALIZATION:                                                          SECTION D
a) Name of Hospital where Admitted: D E V G I R I  U R O L O G Y  C E N T R E
b) Room Category occupied: Day care [ ] Single occupancy [X] Twin sharing [ ] 3 or more beds [ ]
c) Hospitalization due to: Injury [ ] Illness [X] Maternity [ ]
d) Date of Injury / Date Disease first detected / Date of Delivery: 0 2 | 1 0 | 2 6
e) Date of Admission: 1 4 | 1 0 | 2 6   f) Time: 0 8 : 3 0   g) Date of Discharge: 1 6 | 1 0 | 2 6   h) Time: 1 1 : 0 0
i) If Injury give cause: N.A.        j) System of Medicine: ALLOPATHY
DETAILS OF CLAIM:                                                                    SECTION E
a) Details of the treatment expenses claimed
i. Pre-hospitalization Expenses: Rs. 3 8 5 0        ii. Hospitalization Expenses: Rs. 6 8 4 0 0
iii. Post-hospitalization Expenses: Rs. _ _ _ _     iv. Health-Check up Cost: Rs. _ _ _ _
v. Ambulance Charges: Rs. 1 5 0 0                   vi. Others (code): Rs. _ _ _ _
                                                    Total Rs. 7 3 7 5 0
vii. Pre-hospitalization period: 1 2 days   viii. Post-hospitalization period: _ _ days
b) Claim for Domiciliary Hospitalization: [ ] Yes [X] No
DETAILS OF BILLS ENCLOSED:                                                           SECTION F
Sl.No  Bill No        Date        Issued by                    Towards                         Amount (Rs)
1.     DUC/IP/4471    16|10|26    Devgiri Urology Centre       Hospital Main Bill              68400
2.     -              03|10|26    Various                      Pre-hospitalization Bills: 3 Nos 3850
3.     AMB/226        14|10|26    Shree Ambulance Seva          Ambulance                       1500
DETAILS OF PRIMARY INSURED'S BANK ACCOUNT:                                           SECTION G
a) PAN: A B K P K 4 4 1 9 Q   b) Account Number: X X X X X X X 8 8 1 2   e) IFSC Code: M A H B 0 0 0 1 1 0 2
DECLARATION BY THE INSURED:                                                          SECTION H
Date: 2 1 | 1 0 | 2 6     Place: PUNE              Signature of the Insured: (sd)
--------------------------------------------------------------------------------------------
CLAIM FORM FOR HEALTH INSURANCE POLICIES OF BHARAT RAKSHA HEALTH INSURANCE LTD - PART B
TO BE FILLED IN BY THE HOSPITAL
DETAILS OF HOSPITAL                                                                  SECTION A
a) Name of the hospital: D E V G I R I  U R O L O G Y  C E N T R E
b) Hospital ID: H S P 0 0 4 4 1 9   c) Type of Hospital: Network [X] Non Network [ ]
d) Name of the treating doctor: D E S H P A N D E   A N I R U D D H A
e) Qualification: MS, MCh (URO)   f) Registration No. with State Code: M M C 2 0 0 9 / 0 4 / 1 1 8 7
DETAILS OF THE PATIENT ADMITTED                                                      SECTION B
a) Name of the Patient: K U L K A R N I   M E D H A
b) IP Registration Number: I P 2 6 / 1 9 0 2 2   c) Gender: Male [ ] Female [X]   d) Age: Years 5 2 Months 0 4
f) Date of Admission: 1 4 | 1 0 | 2 6   g) Time: 0 8 : 3 0   h) Date of Discharge: 1 6 | 1 0 | 2 6   i) Time: 1 1 : 0 0
j) Type of Admission: Emergency [ ] Planned [X] Day Care [ ] Maternity [ ]
l) Status at time of discharge: Discharge to home [X]          m) Total claimed amount: 6 8 4 0 0
DETAILS OF AILMENT DIAGNOSED (PRIMARY)                                               SECTION C
a) ICD 10 Codes     Description                     b) ICD 10 PCS    Description
i. Primary Diagnosis: N20.1  CALCULUS OF URETER, LEFT    i. Procedure 1: 0TC78ZZ  URETEROSCOPIC LITHOTRIPSY (URSL), LEFT
ii. Additional Diagnosis: N13.3  HYDRONEPHROSIS, LEFT    ii. Procedure 2: 0T778DZ  DJ STENT PLACEMENT, LEFT URETER
iii. Co-morbidities: E11.9  TYPE 2 DIABETES MELLITUS     iii. Procedure 3: ---
                                                         iv. Details of Procedure: URSL WITH DJ STENTING UNDER SA
d) Pre-authorization obtained: [X] Yes [ ] No   e) Pre-authorization Number: P A 2 6 1 1 8 8 3 0
g) Hospitalization due to Injury: [ ] Yes [X] No
DECLARATION BY THE HOSPITAL      Date: 1 6 | 1 0 | 2 6   Signature and Seal of the Hospital Authority
""", name="Kulkarni Medha Shridhar", age=52, gender="female", hosp="Devgiri Urology Centre", city=None,
    policy="BRH/FAM/2026/330571", adm="2026-10-14", dis="2026-10-16",
    dx=[("Calculus of ureter, left", "N20.1"), ("Hydronephrosis, left", "N13.3"), ("Type 2 diabetes mellitus", "E11.9")],
    proc=["Ureteroscopic lithotripsy (URSL), left", "DJ stent placement, left ureter"],
    items=[("Pre-hospitalization Expenses", "other", None, 3850), ("Hospitalization Expenses", "other", None, 68400),
           ("Ambulance Charges", "other", None, 1500)],
    total=73750)

add("h02", "en", "claim_form", """
CLAIM FORM - PART A  (TO BE FILLED IN BY THE INSURED)          BHARAT RAKSHA HEALTH INSURANCE LTD
The issue of this Form is not to be taken as an admission of liability
DETAILS OF PRIMARY INSURED:
a) Policy No: B R H / S N R / 2 0 2 6 / 1 1 8 4 2 0     b) Sl. No/ Certificate No: _ _
c) Company/ TPA ID No: _ _ _ _
d) Name : R A O   S U D H A K A R   K
e) Address : D - 4 0 2 ,  S E A  B R E E Z E  A P T S ,  M V P  C O L O N Y
   City: V I S A K H A P A T N A M     State: A N D H R A  P R A D E S H     Pin Code: 5 3 0 0 1 7
DETAILS OF INSURANCE HISTORY:
a) Currently covered by any other Mediclaim / Health Insurance: [ ] Yes [X] No
b) Date of commencement of first Insurance without break: 1 5 | 0 7 | 1 9
d) Have you been hospitalized in the last four years since inception of the contract? [X] Yes [ ] No
   Date: 0 8 | 2 4    Diagnosis: COMMUNITY ACQUIRED PNEUMONIA
e) Previously covered by any other Mediclaim / Health insurance : [ ] Yes [X] No
DETAILS OF INSURED PERSON HOSPITALIZED:
a) Name: R A O   V E N K A T A   R A M A N A
b) Gender: Male [X] Female [ ]   c) Age: years 7 8 months 0 8   d) Date of Birth: 0 2 | 0 3 | 4 8
e) Relationship to Primary insured: Self [ ] Spouse [ ] Child [ ] Father [X] Mother [ ]
f) Occupation: Retired [X]
DETAILS OF HOSPITALIZATION:
a) Name of Hospital where Admitted: S R I  S A I  N U R S I N G  H O M E
b) Room Category occupied: Twin sharing [X]
c) Hospitalization due to: Injury [ ] Illness [X] Maternity [ ]
d) Date of Injury / Date Disease first detected / Date of Delivery: 2 0 | 1 0 | 2 6
e) Date of Admission: 2 2 | 1 0 | 2 6   f) Time: 2 3 : 4 0   g) Date of Discharge: 2 7 | 1 0 | 2 6   h) Time: 1 2 : 0 0
j) System of Medicine: ALLOPATHY
DETAILS OF CLAIM:
a) Details of the treatment expenses claimed
i. Pre-hospitalization Expenses: Rs. 2 1 4 0          ii. Hospitalization Expenses: Rs. 4 6 8 5 0
iii. Post-hospitalization Expenses: Rs. 3 3 0 0        iv. Health-Check up Cost: Rs. _ _
v. Ambulance Charges: Rs. _ _                          vi. Others (code): Rs. _ _
                                                       Total Rs. 5 2 2 9 0
vii. Pre-hospitalization period: 0 2 days    viii. Post-hospitalization period: 3 0 days
Claim Documents Submitted- Check List: [X] Claim Form Duly signed [X] Hospital Main Bill [X] Hospital Discharge Summary
[X] Pharmacy Bill [X] Investigation Reports [X] Doctor's Prescriptions
DETAILS OF BILLS ENCLOSED:
Sl.No  Bill No     Date       Issued by              Towards                           Amount (Rs)
1.     SSN/2210    27|10|26   Sri Sai Nursing Home    Hospital Main Bill                46850
2.     -           20|10|26   Various                 Pre-hospitalization Bills: 2 Nos  2140
3.     -           25|11|26   Various                 Post-hospitalization Bills: 4 Nos 3300
DETAILS OF PRIMARY INSURED'S BANK ACCOUNT:
a) PAN: A F R P R 2 2 0 8 L   c) Bank Name and Branch: A N D H R A  B A N K ,  M V P  C O L O N Y
DECLARATION BY THE INSURED:  Date: 0 4 | 1 2 | 2 6    Place: VISAKHAPATNAM     Signature of the Insured: (sd)
""", name="Rao Venkata Ramana", age=78, gender="male", hosp="Sri Sai Nursing Home", city=None,
    policy="BRH/SNR/2026/118420", adm="2026-10-22", dis="2026-10-27",
    items=[("Pre-hospitalization Expenses", "other", None, 2140), ("Hospitalization Expenses", "other", None, 46850),
           ("Post-hospitalization Expenses", "other", None, 3300)],
    total=52290)

add("h03", "mixed", "claim_form", """
दावा प्रपत्र - भाग ख (अस्पताल द्वारा भरा जाए)          CLAIM FORM - PART B (TO BE FILLED IN BY THE HOSPITAL)
भारत रक्षा हेल्थ इंश्योरेंस लि.                           (बड़े अक्षरों में भरें / To be filled in block letters)
अस्पताल का विवरण / DETAILS OF HOSPITAL
क) अस्पताल का नाम / a) Name of the hospital: M A R U D H A R   H E A R T   C E N T R E
ख) अस्पताल आईडी / b) Hospital ID: _ _ _ _     ग) अस्पताल का प्रकार / c) Type: नेटवर्क Network [ ]  नॉन-नेटवर्क Non Network [X]
घ) उपचार करने वाले डॉक्टर / d) Name of the treating doctor: R A T H O R E   D E V E N D R A   S I N G H
ङ) योग्यता / e) Qualification: MD, DM (CARDIOLOGY)
भर्ती मरीज़ का विवरण / DETAILS OF THE PATIENT ADMITTED
क) मरीज़ का नाम / a) Name of the Patient: B H A N S A L I   K A N T A
ख) आईपी पंजीकरण संख्या / b) IP Registration Number: M H C / 2 6 / 0 8 8 1
ग) लिंग / c) Gender: पुरुष Male [ ]  महिला Female [X]      घ) आयु / d) Age: Years 6 6
च) भर्ती की तिथि / f) Date of Admission: 0 5 | 1 1 | 2 6   छ) समय / g) Time: 0 9 : 1 5
ज) छुट्टी की तिथि / h) Date of Discharge: 0 9 | 1 1 | 2 6
ञ) भर्ती का प्रकार / j) Type of Admission: आपातकालीन Emergency [X]  नियोजित Planned [ ]
ड) छुट्टी के समय स्थिति / l) Status at time of discharge: घर भेजा गया Discharge to home [X]
ढ) कुल दावा राशि / m) Total claimed amount: 1 8 4 5 0 0
निदान किए गए रोग का विवरण / DETAILS OF AILMENT DIAGNOSED (PRIMARY)
क) ICD 10 कोड / ICD 10 Codes                    ख) ICD 10 PCS
i. मुख्य निदान / Primary Diagnosis: I21.0  ACUTE ANTERIOR WALL MYOCARDIAL INFARCTION
ii. अतिरिक्त निदान / Additional Diagnosis: I10  ESSENTIAL HYPERTENSION
i. प्रक्रिया 1 / Procedure 1: 027034Z  PTCA WITH DRUG ELUTING STENT TO LAD
घ) पूर्व-अनुमति ली गई / d) Pre-authorization obtained: हाँ Yes [ ]  नहीं No [X]
च) कारण / f) If authorization not obtained, give reason: EMERGENCY ADMISSION, REIMBURSEMENT CLAIM
छ) चोट के कारण भर्ती / g) Hospitalization due to Injury: हाँ Yes [ ]  नहीं No [X]
नॉन-नेटवर्क अस्पताल के लिए अतिरिक्त विवरण / ADDITIONAL DETAILS IN CASE OF NON NETWORK HOSPITAL
क) अस्पताल का पता / a) Address of the Hospital: 1 2 ,  P A O T A  C I R C L E ,  R E S I D E N C Y  R O A D
   शहर / City: J O D H P U R     राज्य / State: R A J A S T H A N     पिन / Pin Code: 3 4 2 0 0 6
ङ) इनपेशेंट बेड / e) Number of Inpatient beds: 4 0    च) सुविधाएँ / f) Facilities: OT: Yes [X]  ICU: Yes [X]
अस्पताल द्वारा घोषणा / DECLARATION BY THE HOSPITAL     दिनांक / Date: 1 0 | 1 1 | 2 6   स्थान / Place: JODHPUR
""", name="Bhansali Kanta", age=66, gender="female", hosp="Marudhar Heart Centre", city="Jodhpur",
    adm="2026-11-05", dis="2026-11-09",
    dx=[("Acute anterior wall myocardial infarction", "I21.0"), ("Essential hypertension", "I10")],
    proc=["PTCA with drug eluting stent to LAD"],
    total=184500)

add("h04", "en", "claim_form", """
CLAIM FORM - PART B                       TO BE FILLED IN BY THE HOSPITAL
Please include the original preauthorization request form in lieu of PART A
DETAILS OF HOSPITAL
a) Name of the hospital: A V A D H   M A T E R N I T Y   &   N U R S I N G   H O M E
b) Hospital ID: H S P 0 1 7 7 2 0   c) Type of Hospital: Network [X] Non Network [ ]
d) Name of the treating doctor: S R I V A S T A V A   N I D H I       e) Qualification: MS (OBG)
DETAILS OF THE PATIENT ADMITTED
a) Name of the Patient: S A X E N A   P R A G Y A
b) IP Registration Number: A M H / 2 6 / 3 3 1 8    c) Gender: Male [ ] Female [X]
d) Age: Years 2 9 Months 0 7     e) Date of birth: 1 7 | 0 4 | 9 7
f) Date of Admission: 1 8 | 1 1 | 2 6   g) Time: 0 2 : 1 0   h) Date of Discharge: 2 1 | 1 1 | 2 6   i) Time: 1 0 : 3 0
j) Type of Admission: Emergency [ ] Planned [ ] Day Care [ ] Maternity [X]
k) If Maternity  i. Date of Delivery: 1 8 | 1 1 | 2 6    ii. Gravida Status: G 2 P 1
l) Status at time of discharge: Discharge to home [X]       m) Total claimed amount: 6 2 5 0 0
DETAILS OF AILMENT DIAGNOSED (PRIMARY)
a) ICD 10 Codes / Description                       b) ICD 10 PCS / Description
i. Primary Diagnosis: O32.1  BREECH PRESENTATION      i. Procedure 1: 10D00Z1  LOWER SEGMENT CAESAREAN SECTION (LSCS)
ii. Additional Diagnosis: O34.21  PREVIOUS CAESAREAN SECTION SCAR
                                                      iv. Details of Procedure: EMERGENCY LSCS UNDER SA. LIVE FEMALE
                                                          BABY, 2.9 KG, APGAR 8/9.
d) Pre-authorization obtained: [X] Yes [ ] No   e) Pre-authorization Number: C L / P A / 2 6 / 7 7 1 0 9
g) Hospitalization due to Injury: [ ] Yes [X] No
CLAIM DOCUMENTS SUBMITTED - CHECK LIST
[X] Claim Form duly signed   [X] Original Pre-authorization request   [X] Copy of the Pre-authorization approval letter
[X] Hospital Discharge summary   [X] Operation Theatre notes   [X] Hospital main bill   [X] Hospital break-up bill
DECLARATION BY THE HOSPITAL    Date: 2 1 | 1 1 | 2 6
""", name="Saxena Pragya", age=29, gender="female", hosp="Avadh Maternity & Nursing Home", city=None,
    adm="2026-11-18", dis="2026-11-21",
    dx=[("Breech presentation", "O32.1"), ("Previous caesarean section scar", "O34.21")],
    proc=["Lower segment caesarean section (LSCS)"],
    total=62500)

add("h05", "en", "claim_form", """
CLAIM FORM - PART B  (TO BE FILLED IN BY THE HOSPITAL)
DETAILS OF HOSPITAL
a) Name of the hospital: K O N K A N   T R A U M A   &   O R T H O   C E N T R E
b) Hospital ID: H S P 0 2 2 0 9 1   c) Type of Hospital: Network [X] Non Network [ ]
d) Name of the treating doctor: P A T I L   S A M E E R   R       e) Qualification: MS (ORTHO)
DETAILS OF THE PATIENT ADMITTED
a) Name of the Patient: S H A I K H   A R I F
b) IP Registration Number: K T C 2 6 1 2 0 4   c) Gender: Male [X] Female [ ]   d) Age: Years 3 4
f) Date of Admission: 0 3 | 1 2 | 2 6   g) Time: 2 1 : 1 0   h) Date of Discharge: 0 8 | 1 2 | 2 6
j) Type of Admission: Emergency [X] Planned [ ] Day Care [ ] Maternity [ ]
l) Status at time of discharge: Discharge to home [X]       m) Total claimed amount: 1 2 6 8 0 0
DETAILS OF AILMENT DIAGNOSED (PRIMARY)
i. Primary Diagnosis: S82.2  FRACTURE SHAFT OF TIBIA, RIGHT
ii. Additional Diagnosis: S52.5  FRACTURE LOWER END OF RADIUS, RIGHT
i. Procedure 1: 0QSG04Z  INTRAMEDULLARY INTERLOCKING NAILING, RIGHT TIBIA
ii. Procedure 2: 0PSJ04Z  CLOSED REDUCTION AND K-WIRE FIXATION, RIGHT DISTAL RADIUS
d) Pre-authorization obtained: [X] Yes [ ] No   e) Pre-authorization Number: P A - 2 6 - 2 0 4 1 1 8
g) Hospitalization due to Injury: [X] Yes [ ] No   i. If Yes, give cause: Self-inflicted [ ] Road Traffic Accident [X]
ii. Test conducted to establish substance abuse: [ ] Yes [X] No   iii. If Medico legal: [X] Yes [ ] No
iv. Reported to Police: [X] Yes [ ] No   v. FIR no. 0 4 1 2 / 2 0 2 6
DECLARATION BY THE HOSPITAL     Date: 0 8 | 1 2 | 2 6
""", name="Shaikh Arif", age=34, gender="male", hosp="Konkan Trauma & Ortho Centre", city=None,
    adm="2026-12-03", dis="2026-12-08",
    dx=[("Fracture shaft of tibia, right", "S82.2"), ("Fracture lower end of radius, right", "S52.5")],
    proc=["Intramedullary interlocking nailing, right tibia", "Closed reduction and K-wire fixation, right distal radius"],
    total=126800)

add("h16", "en", "claim_form", """
CLAIM FORM - PART A                     BHARAT RAKSHA HEALTH INSURANCE LTD - GROUP MEDICLAIM
DETAILS OF PRIMARY INSURED:
a) Policy No: B R H / G R P / 2 0 2 6 / 0 0 7 7 3 1    b) Sl. No/ Certificate No: E M P 2 2 1 9 0 4
c) Company/ TPA ID No: M D I - 0 0 9
d) Name : D A S   S O U M I T R A
e) Address : 7 B ,  L A K E  T E R R A C E ,  B A L L Y G U N G E    City: K O L K A T A   Pin Code: 7 0 0 0 2 9
DETAILS OF INSURANCE HISTORY:
a) Currently covered by any other Mediclaim / Health Insurance: [ ] Yes [X] No
d) Have you been hospitalized in the last four years since inception of the contract? [ ] Yes [X] No
DETAILS OF INSURED PERSON HOSPITALIZED:
a) Name: D A S   A R N A V
b) Gender: Male [X] Female [ ]   c) Age: years 0 7 months 0 3   d) Date of Birth: 1 4 | 0 8 | 1 9
e) Relationship to Primary insured: Self [ ] Spouse [ ] Child [X]
f) Occupation: Student [X]
DETAILS OF HOSPITALIZATION:
a) Name of Hospital where Admitted: E A S T E R N   C H I L D R E N ' S   H O S P I T A L
b) Room Category occupied: Single occupancy [X]
c) Hospitalization due to: Injury [ ] Illness [X] Maternity [ ]
d) Date of Injury / Date Disease first detected / Date of Delivery: 0 7 | 1 1 | 2 6
e) Date of Admission: 0 9 | 1 1 | 2 6   g) Date of Discharge: 1 2 | 1 1 | 2 6
DETAILS OF CLAIM:
a) Details of the treatment expenses claimed
i. Pre-hospitalization Expenses: Rs. 1 2 5 0          ii. Hospitalization Expenses: Rs. 3 8 6 0 0
iii. Post-hospitalization Expenses: Rs. _ _            v. Ambulance Charges: Rs. _ _
                                                       Total Rs. 3 9 8 5 0
c) Details of Lump sum / cash benefit claimed:
i. Hospital Daily Cash: Rs. 3 0 0 0      ii. Surgical Cash: Rs. _ _
                                          Total Rs. 3 0 0 0
DETAILS OF BILLS ENCLOSED:
1.  ECH/IP/26/5512   12|11|26   Eastern Children's Hospital   Hospital Main Bill               38600
2.  -                07|11|26   Various                       Pre-hospitalization Bills: 2 Nos 1250
DECLARATION BY THE INSURED:  Date: 2 0 | 1 1 | 2 6    Place: KOLKATA
""", name="Das Arnav", age=7, gender="male", hosp="Eastern Children's Hospital", city=None,
    policy="BRH/GRP/2026/007731", adm="2026-11-09", dis="2026-11-12",
    items=[("Pre-hospitalization Expenses", "other", None, 1250), ("Hospitalization Expenses", "other", None, 38600)],
    total=39850)

# ===================== CASHLESS PRE-AUTHORISATION (Part C) =====================

add("h06", "en", "claim_form", """
REQUEST FOR CASHLESS HOSPITALISATION FOR HEALTH INSURANCE POLICY - PART C (Revised)
(To be filled in block letters)
Name of the TPA / Insurance Company: BHARAT RAKSHA HEALTH INSURANCE LTD    Toll free phone: 1800-XXX-XXXX
Details of the hospital: Name of the hospital: KOVAI EYE & RETINA HOSPITAL
Address: 214, Avinashi Road, Peelamedu, Coimbatore - 641004      Rohini ID: 8 9 0 0 0 8 0 1 2 3 4 5 6
TO BE FILLED BY INSURED / PATIENT
a) Name of the patient: L A L I T H A   K R I S H N A M U R T H Y
b) Gender: Male [ ] Female [X]   c) Age: Years 6 1 Months 0 3   d) Date of Birth: 0 9 | 0 8 | 6 5
e) Contact number: 9 4 4 3 1 0 2 2 8 5    f) Contact number of attending relative: 9 8 4 0 5 5 1 0 3 2
g) Insured card ID number: B R H - 4 4 7 0 9 1 - 0 1
h) Policy number / Name of corporate: B R H / I N D / 2 0 2 6 / 4 4 7 0 9 1     i) Employee ID: _ _
j) Currently do you have any other mediclaim / health insurance: [X] Yes [ ] No
   Company name: SURAKSHA GENERAL     Give details: S G I / I N D / 2 0 2 6 / 0 0 5 5 1 2
k) Do you have a family physician: [X] Yes   Name: DR. S. RAGHAVAN   Contact: 9 4 4 3 0 0 1 2 1 7
l) Occupation of insured patient: RETIRED TEACHER
m) Address of insured patient: 3/11, SECOND CROSS ST, WEST MAMBALAM, CHENNAI - 600033
TO BE FILLED BY THE TREATING DOCTOR / HOSPITAL
a) Name of the treating doctor: DR. M. SENTHIL KUMAR     b) Contact number: 0 4 2 2 4 3 3 1 2 0 0
c) Name of illness / disease with presenting complaints: PROGRESSIVE PAINLESS DIMINUTION OF VISION, RIGHT EYE
d) Relevant clinical findings: VA RE 6/36, LE 6/9. RE NUCLEAR SCLEROSIS GR III.
e) Duration of the present ailment: 0 8 months   i. Date of first consultation: 1 2 | 1 0 | 2 6
f) Provisional diagnosis: IMMATURE SENILE CATARACT, RIGHT EYE      i. ICD 10 code: H 2 5 . 1
g) Proposed line of treatment: Medical management [ ] Surgical management [X] Intensive care [ ] Investigation [ ]
h) If surgical, name of surgery: PHACOEMULSIFICATION WITH FOLDABLE IOL, RIGHT EYE    i. ICD 10 PCS code: 0 8 R J 3 J Z
DETAILS OF THE PATIENT ADMITTED
a) Date of admission: 0 2 | 1 2 | 2 6    b) Time: 0 7 : 0 0
c) Is this an emergency / a planned hospitalization event: Emergency [ ] Planned [X]
d) Expected number of days stay in hospital: 0 1 days    e) Days in ICU: 0 0 days    f) Room type: DAY CARE
g) Per day room rent + nursing & service charges + patient's diet: Rs. 2 5 0 0
h) Expected cost for investigation + diagnostic: Rs. 1 8 0 0
i) ICU charges: Rs. NIL
j) OT charges: Rs. 6 0 0 0
k) Professional fees surgeon + anaesthetist fees + consultation charges: Rs. 1 4 0 0 0
l) Medicines + consumables + cost of implants (if applicable please specify): Rs. 1 1 5 0 0  (FOLDABLE IOL Rs. 8200)
m) Other hospital expenses if any: Rs. NIL
n) All-inclusive package charges if any applicable: Rs. ---
o) Sum total expected cost of hospitalisation: Rs. 3 5 8 0 0
Mandatory past history of any chronic illness: Diabetes [ ] Heart disease [ ] Hypertension [ ] Hyperlipidemias [ ]
Osteoarthritis [ ] Asthma/COPD/Bronchitis [ ] Cancer [ ] Alcohol or drug abuse [ ] Any HIV or STD [ ]  - NONE
DECLARATION (by patient / insured)   Date: 2 8 | 1 1 | 2 6   Time: 1 1 : 4 0
""", name="Lalitha Krishnamurthy", age=61, gender="female", hosp="Kovai Eye & Retina Hospital", city="Coimbatore",
    policy="BRH/IND/2026/447091", adm="2026-12-02",
    dx=[("Immature senile cataract, right eye", "H25.1")],
    proc=["Phacoemulsification with foldable IOL, right eye"],
    items=[("Per day room rent + nursing & service charges + patient's diet", "room", None, 2500),
           ("Expected cost for investigation + diagnostic", "investigation", None, 1800),
           ("OT charges", "procedure", None, 6000),
           ("Professional fees surgeon + anaesthetist fees + consultation charges", "procedure", None, 14000),
           ("Medicines + consumables + cost of implants", "consumables", None, 11500)],
    total=35800)

add("h07", "hinglish", "claim_form", """
MEDIFAST TPA - CASHLESS PRE-AUTHORISATION REQUEST
Insurer: Bharat Raksha Health Insurance            Date of request: 11/12/2026
Hospital: SARTHAK GASTRO & LIVER CLINIC, 42 Saket Nagar, Indore (MP)       Rohini ID: 8900080776521
Patient: JITENDRA KUSHWAHA        Age/Sex: 47 / M        Insured card ID: BRH-602217-01
Policy No: BRH/IND/2026/602217     Family physician: Dr. Ashok Jain, Dewas
Presenting complaints: Mareez ko 3 din se pet ke daayein taraf neeche dard hai, saath mein
halka bukhar aur do baar ulti hui. Kal raat se dard badh gaya, chalne mein takleef hai.
Clinical findings: McBurney point tenderness +, rebound +, TLC 14,800. USG: inflamed appendix 9 mm.
Past history: Hernia ka operation 2019 mein hua tha (left inguinal hernioplasty). DM/HTN nahi hai.
Provisional diagnosis: Acute appendicitis (K35.80)
Proposed line of treatment: Surgical - Laparoscopic appendicectomy
Emergency / Planned: EMERGENCY        Date of admission: 11/12/2026   Time: 10:20
Expected stay: 3 din (ICU: nil)       Room: Semi-private
Estimated cost:
  Room rent (3 din x 2,200) ........................ 6,600
  Investigations ................................... 4,500
  OT charges ....................................... 12,000
  Surgeon + anaesthetist fees ...................... 22,000
  Medicines & consumables .......................... 9,400
  Total expected cost .............................. 54,500
Note: Mareez ke bhai ka number 98260 xxxxx. Approval jaldi chahiye, surgery aaj shaam plan hai.
""", name="Jitendra Kushwaha", age=47, gender="male", hosp="Sarthak Gastro & Liver Clinic", city="Indore",
    policy="BRH/IND/2026/602217", adm="2026-12-11",
    dx=[("Acute appendicitis", "K35.80")], proc=["Laparoscopic appendicectomy"],
    items=[("Room rent", "room", 3, 6600), ("Investigations", "investigation", None, 4500),
           ("OT charges", "procedure", None, 12000), ("Surgeon + anaesthetist fees", "procedure", None, 22000),
           ("Medicines & consumables", "consumables", None, 9400)],
    total=54500)

add("h08", "hi", "claim_form", """
भारत रक्षा हेल्थ इंश्योरेंस लि.
नकद रहित (कैशलेस) उपचार हेतु पूर्व-अनुमति अनुरोध
अस्पताल: श्री गणेश हड्डी एवं जोड़ अस्पताल, तेलीबांधा, रायपुर (छ.ग.)
बीमित व्यक्ति (पॉलिसीधारक): रामेश्वर बघेल
मरीज़ का नाम: श्रीमती सावित्री बघेल          पॉलिसीधारक से संबंध: पत्नी
आयु: ५८ वर्ष        लिंग: महिला
पॉलिसी संख्या: BRH/FAM/2026/552310        सदस्य आईडी: BRH-552310-02
उपचार करने वाले डॉक्टर: डॉ. अमित तिवारी (एम.एस. अस्थि रोग)
मुख्य शिकायत: पिछले ४ वर्षों से दाएँ घुटने में दर्द, सीढ़ी चढ़ने व चलने में कठिनाई।
अस्थायी निदान: दाएँ घुटने का गंभीर ऑस्टियोआर्थराइटिस (M17.11)
प्रस्तावित उपचार: दाएँ घुटने का पूर्ण प्रत्यारोपण (TKR)
भर्ती का प्रकार: नियोजित        प्रस्तावित भर्ती तिथि: ०६/१२/२०२६
अनुमानित अवधि: ५ दिन
अनुमानित खर्च:
   कमरा (५ दिन × ३,०००) ................ ₹ १५,०००
   जाँच ................................ ₹ ६,५००
   ओटी शुल्क ........................... ₹ २५,०००
   सर्जन व एनेस्थीसिया शुल्क ............ ₹ ६०,०००
   इम्प्लांट (घुटना) .................... ₹ १,१०,०००
   दवाइयाँ ............................. ₹ १८,०००
   कुल अनुमानित खर्च ................... ₹ २,३४,५००
घोषणा: ऊपर दी गई जानकारी सत्य है।        दिनांक: ०२/१२/२०२६
""", name="सावित्री बघेल", age=58, gender="female", hosp="श्री गणेश हड्डी एवं जोड़ अस्पताल", city="रायपुर",
    policy="BRH/FAM/2026/552310", adm="2026-12-06",
    dx=[("Severe osteoarthritis of right knee", "M17.11")], proc=["Total knee replacement (TKR), right"],
    items=[("कमरा", "room", 5, 15000), ("जाँच", "investigation", None, 6500), ("ओटी शुल्क", "procedure", None, 25000),
           ("सर्जन व एनेस्थीसिया शुल्क", "procedure", None, 60000), ("इम्प्लांट (घुटना)", "consumables", None, 110000),
           ("दवाइयाँ", "pharmacy", None, 18000)],
    total=234500)

# ===================== MULTI-PAGE BILLS =====================

add("h09", "en", "hospital_bill", """
SHANTIVAN MULTISPECIALITY HOSPITAL
Gangapur Road, Nashik - 422013   |  Ph: 0253-2xxxxxx  |  GSTIN: 27AAKCS5521M1ZQ
                         IN-PATIENT FINAL BILL                         Page 1 of 3
Bill No : SMH/IP/26-27/04418           Bill Date : 16-Nov-2026
Patient : Mrs. SUREKHA BORSE           Age/Sex : 57 Yrs / Female        UHID: SMH0098812
Adm Date: 12-Nov-2026 07:45            Disch Date: 16-Nov-2026 12:30    IP No: 26/3391
Consultant: Dr. Kedar Joshi (MS, FMAS)        Payer: HEALTHLINE TPA / BRH
Policy No: BRH/FAM/2026/610294         Claim No: HLT/26/CL/449017
Diagnosis: Acute calculous cholecystitis      Procedure: Laparoscopic cholecystectomy
-----------------------------------------------------------------------------------
Sr  Particulars                         Qty     Rate        Amount
1   Room Rent (Semi-Private)             4      2,800.00    11,200.00
2   Nursing Charges                      4        600.00     2,400.00
3   RMO Charges                          4        400.00     1,600.00
                                         Page Total :        15,200.00
                                         Carried Forward :   15,200.00
-----------------------------------------------------------------------------------
SHANTIVAN MULTISPECIALITY HOSPITAL       IN-PATIENT FINAL BILL      Page 2 of 3
Patient : Mrs. SUREKHA BORSE    IP No: 26/3391    Bill No : SMH/IP/26-27/04418
                                         Brought Forward :   15,200.00
4   Surgeon Fee (Lap Cholecystectomy)    1     25,000.00    25,000.00
5   Anaesthetist Fee                     1      8,000.00     8,000.00
6   OT Charges                           1     12,000.00    12,000.00
7   Laparoscopy Instrument Charges       1      6,500.00     6,500.00
                                         Page Total :        51,500.00
                                         Carried Forward :   66,700.00
-----------------------------------------------------------------------------------
SHANTIVAN MULTISPECIALITY HOSPITAL       IN-PATIENT FINAL BILL      Page 3 of 3
Patient : Mrs. SUREKHA BORSE    IP No: 26/3391    Bill No : SMH/IP/26-27/04418
                                         Brought Forward :   66,700.00
8   Pharmacy (as per annexure)                              14,380.00
9   Consumables                                              5,920.00
10  Laboratory Investigations                                6,450.00
11  USG Abdomen                          1      1,800.00     1,800.00
12  Consultant Visits                    4        800.00     3,200.00
                                         Gross Total :       98,450.00
                                         Less: Hospital Discount :  2,450.00
                                         Net Bill Amount :   96,000.00
     Less: Advance Received (Rcpt No. 1102 dt 12-Nov-2026) :  20,000.00
     Amount Approved by TPA (Final) :                         70,000.00
     Balance Payable by Patient :                              6,000.00
Amount in words: Rupees Ninety Six Thousand Only (Net Bill)
GST: Healthcare services exempt. Room rent below Rs 5,000/day - no GST.
                                               Authorised Signatory (Billing)
""", name="Surekha Borse", age=57, gender="female", hosp="Shantivan Multispeciality Hospital", city="Nashik",
    policy="BRH/FAM/2026/610294", claim="HLT/26/CL/449017", adm="2026-11-12", dis="2026-11-16",
    dx=[("Acute calculous cholecystitis", None)], proc=["Laparoscopic cholecystectomy"],
    items=[("Room Rent (Semi-Private)", "room", 4, 11200), ("Nursing Charges", "other", 4, 2400),
           ("RMO Charges", "consultation", 4, 1600), ("Surgeon Fee (Lap Cholecystectomy)", "procedure", 1, 25000),
           ("Anaesthetist Fee", "procedure", 1, 8000), ("OT Charges", "procedure", 1, 12000),
           ("Laparoscopy Instrument Charges", "procedure", 1, 6500), ("Pharmacy (as per annexure)", "pharmacy", None, 14380),
           ("Consumables", "consumables", None, 5920), ("Laboratory Investigations", "investigation", None, 6450),
           ("USG Abdomen", "investigation", 1, 1800), ("Consultant Visits", "consultation", 4, 3200)],
    total=98450, disc=2450, net=96000)

add("h10", "en", "pharmacy_bill", """
SHANTIVAN HOSPITAL PHARMACY                                   DL No: KOP/20B/1187, 21B/1187
Station Road, Kolhapur - 416001       GSTIN: 27AAKCS5521M2ZP        TAX INVOICE   Page 1/2
Inv No: SHP/26/18842      Date: 22/11/2026      IP Patient: Mr. GURMEET SINGH BHATIA
IP No: 26/7781   Bed: 304      Prescribed by: Dr. A. Kulkarni (MD Med)
Sl  Product                       Batch      Exp     Qty    MRP      Amount
1   INJ CEFTRIAXONE 1G            CF2611     08/28    6     68.50    411.00
2   INJ PANTOPRAZOLE 40MG         PZ0942     05/28    6     52.00    312.00
3   IV NS 500ML                   NS7710     11/28    8     32.00    256.00
4   IV RL 500ML                   RL2203     10/28    6     34.50    207.00
5   IV SET                        IS0091     03/29    2     85.00    170.00
6   IV CANNULA 20G                IC4410     12/29    2    120.00    240.00
7   TAB PARACETAMOL 650           PC6619     06/28   15      2.10     31.50
                                              Page Total :         1,627.50
-------------------------------------- contd... ----------------------------------------
SHANTIVAN HOSPITAL PHARMACY      Inv No: SHP/26/18842     Page 2/2
Sl  Product                       Batch      Exp     Qty    MRP      Amount
8   SYP LACTULOSE 200ML           LC0311     02/28    1    245.00    245.00
9   INJ ONDANSETRON 4MG           ON5521     09/28    4     18.75     75.00
10  GLOVES (STERILE)              GL1902     01/30   10     22.00    220.00
11  TAB RIFAXIMIN 550             RF0877     07/28   10     38.40    384.00
12  INJ VITAMIN K 10MG            VK2210     04/28    3     27.00     81.00
                                         Total :           2,632.50
                                         Less Disc @10% :    263.25
                                         Net Amount :      2,369.25
                                         Round Off :          -0.25
                                         Net Payable :     2,369.00
(MRP inclusive of GST.  CGST 6% : 140.95   SGST 6% : 140.95  - included above)
Goods once sold will not be taken back.                  For SHANTIVAN HOSPITAL PHARMACY
""", name="Gurmeet Singh Bhatia", gender="male", hosp="Shantivan Hospital Pharmacy", city="Kolhapur",
    items=[("INJ CEFTRIAXONE 1G", "pharmacy", 6, 411), ("INJ PANTOPRAZOLE 40MG", "pharmacy", 6, 312),
           ("IV NS 500ML", "other", 8, 256), ("IV RL 500ML", "other", 6, 207), ("IV SET", "consumables", 2, 170),
           ("IV CANNULA 20G", "consumables", 2, 240), ("TAB PARACETAMOL 650", "pharmacy", 15, 31.5),
           ("SYP LACTULOSE 200ML", "pharmacy", 1, 245), ("INJ ONDANSETRON 4MG", "pharmacy", 4, 75),
           ("GLOVES (STERILE)", "consumables", 10, 220), ("TAB RIFAXIMIN 550", "pharmacy", 10, 384),
           ("INJ VITAMIN K 10MG", "pharmacy", 3, 81)],
    total=2632.5, disc=263.25, net=2369)

add("h11", "hi", "hospital_bill", """
जीवन ज्योति अस्पताल
मेडिकल कॉलेज रोड, गोरखपुर (उ.प्र.)                                  पृष्ठ १/२
अंतिम बिल (भर्ती मरीज़)
बिल सं.: जेजे/२६/११४५        दिनांक: १५/११/२०२६
मरीज़: श्री रामनरेश निषाद        आयु: ५२ वर्ष
भर्ती: १०/११/२०२६        छुट्टी: १५/११/२०२६
निदान: टाइफाइड बुखार
क्र.  विवरण                                  राशि (₹)
१    कमरा किराया (५ दिन × १,२००)              ६,०००
२    नर्सिंग शुल्क (५ दिन × ३००)               १,५००
३    डॉक्टर विज़िट (५ × ५००)                   २,५००
                               पृष्ठ योग:   १०,०००
------------------------------------------------------------
जीवन ज्योति अस्पताल      बिल सं.: जेजे/२६/११४५      पृष्ठ २/२
                         पिछले पृष्ठ से:   १०,०००
४    जाँच (विडाल, सीबीसी, ब्लड कल्चर)          ३,८५०
५    दवाइयाँ व इंजेक्शन                        ७,४२०
६    ड्रिप व कैनुला                             ९६०
                               कुल योग:    २२,२३०
                     अग्रिम जमा (रसीद ४४१):    ५,०००
                     शेष देय राशि:          १७,२३०
अक्षरों में: बाईस हज़ार दो सौ तीस रुपये मात्र
                                                    लेखा विभाग
""", name="रामनरेश निषाद", age=52, gender="male", hosp="जीवन ज्योति अस्पताल", city="गोरखपुर",
    adm="2026-11-10", dis="2026-11-15", dx=[("Typhoid fever", None)],
    items=[("कमरा किराया", "room", 5, 6000), ("नर्सिंग शुल्क", "other", 5, 1500), ("डॉक्टर विज़िट", "consultation", 5, 2500),
           ("जाँच (विडाल, सीबीसी, ब्लड कल्चर)", "investigation", None, 3850), ("दवाइयाँ व इंजेक्शन", "pharmacy", None, 7420),
           ("ड्रिप व कैनुला", "other", None, 960)],
    total=22230)

add("h12", "hinglish", "hospital_bill", """
AROGYA DAY CARE & ENDOSCOPY CENTRE
Hill Cart Road, Siliguri - 734001                     Day Care Bill
Bill No: ADC/26/2281          Date: 05/12/2026
Patient: BIMAL THAPA          59 Yrs / M        Ref: Dr. P. Lama
Clinical note: Mareez ko 2 mahine se khana khane ke baad pet mein jalan aur bhaari-pan,
kabhi kabhi kaali potty bhi hui. Aaj UGI scopy ki gayi, antrum mein ulcer mila, biopsy bheji.
Impression: Antral gastric ulcer (biopsy awaited)
Procedure done: Upper GI endoscopy with biopsy
Particulars                                   Amount
Day care charges                              1,500
UGI Endoscopy                                 3,500
Biopsy (HPE)                                  1,800
Sedation (anaesthetist)                       1,200
Medicines                                       640
                           Total              8,640
Deposit liya gaya (Rcpt 77)                  10,000
Refund to patient                             1,360
Advice: Report 5 din mein aayegi, tab OPD mein dikhayein. Mirch-masala aur sharab band.
""", name="Bimal Thapa", age=59, gender="male", hosp="Arogya Day Care & Endoscopy Centre", city="Siliguri",
    dx=[("Antral gastric ulcer", None)], proc=["Upper GI endoscopy with biopsy"],
    items=[("Day care charges", "other", None, 1500), ("UGI Endoscopy", "procedure", None, 3500),
           ("Biopsy (HPE)", "investigation", None, 1800), ("Sedation (anaesthetist)", "procedure", None, 1200),
           ("Medicines", "pharmacy", None, 640)],
    total=8640)

# ===================== DISCHARGE SUMMARIES (OCR-garbled / long) =====================

add("h13", "en", "discharge_summary", """
VEMBANAD MISSION HOSPITAL                                    DISCHARGE SUMMARY
Thathampally, Alappuzha - 688013, Kerala              Dept. of Pulmonary Medicine
Name : KURIAKOSE VARKEY          | Consultant : Dr. Reena Thomas MD DNB (Pulm)
Age/Sex : 71 / M  IP No: VMH/26/9  | Unit : PULM - II        Ward: 3B Bed 12
914                               | Referred by : Dr. P. Menon, Changanassery
DOA : 20/11/2026   DOD: 26/11/  | Mode of admission: Emergency, via casualty
2026
DIAGNOSIS: 1. Acute exacerbation of COPD    | Condition at discharge: Stable, on room
2. Type 2 respiratory failure (resolved)     | air, SpO2 92%
Presenting complaints: Breathless- ness x 5 days, increased sputum, fever x 2 days. K/c/o COPD
on inhalers, ex-smoker (40 pack-years).
Course in hospital: Admitted in casualty with ABG pH 7.28, pCO2 68. Started on NIV (BiPAP),
nebulisation (salbutamol + ipratropium), IV methylprednisolone and IV ceftriaxone + azithromycin.
Weaned off NIV on day 3. Sputum culture: H. influenzae, sensitive.
Procedures: Nil
Medications on discharge: Tab Prednisolone 20 mg tapering, Inh Tiotropium + Formoterol,
Tab Azithromycin 500 x 2 more days.
Review: Pulmonary OPD on 10/12/2026 with PFT.
""", name="Kuriakose Varkey", age=71, gender="male", hosp="Vembanad Mission Hospital", city="Alappuzha",
    adm="2026-11-20", dis="2026-11-26",
    dx=[("Acute exacerbation of COPD", None), ("Type 2 respiratory failure", None)])

add("h14", "en", "discharge_summary", """
SUKHNA LAKE HOSPITAL, CHANDIGARH
Sector 6, Chandigarh - 160006            DISCHARGE SUMMARY
Patient: Mrs. Harjinder Kaur Grewal      Age: 64 Yrs   Sex: F     IPD: SLH-26-4471
Admitted: 23-11-2026                     Discharged: 30-11-2026
Consultant: Dr. Manpreet Sodhi (Pulmonology), Dr. A. Bansal (Endocrinology)
FINAL DIAGNOSIS:
  1. Right lower lobe pneumonia
  2. Type 2 diabetes mellitus with hyperglycaemia
PAST HISTORY: Total abdominal hysterectomy (2014). Laparoscopic cholecystectomy (2019).
  K/c/o T2DM x 12 yrs on OHA. No h/o TB.
HISTORY: Fever with chills x 6 days, productive cough, right sided chest pain on breathing.
COURSE: CXR - RLL consolidation. Started on IV piperacillin-tazobactam. In view of slow
  response, fibreoptic bronchoscopy with BAL was done on 26-11-2026 (BAL: Klebsiella, ESBL neg).
  Insulin basal-bolus started, sugars controlled; switched back to OHA + basal insulin.
PROCEDURE THIS ADMISSION: Fibreoptic bronchoscopy with BAL
CONDITION AT DISCHARGE: Afebrile, SpO2 97% on room air.
ADVICE: Tab Cefuroxime 500 BD x 7 days, Tab Metformin 1g BD, Inj Glargine 14 U HS.
FOLLOW UP: 07-12-2026 with CXR and FBS/PPBS.
""", name="Harjinder Kaur Grewal", age=64, gender="female", hosp="Sukhna Lake Hospital", city="Chandigarh",
    adm="2026-11-23", dis="2026-11-30",
    dx=[("Right lower lobe pneumonia", None), ("Type 2 diabetes mellitus with hyperglycaemia", None)],
    proc=["Fibreoptic bronchoscopy with BAL"])

add("h15", "hinglish", "discharge_summary", """
PATNA GASTRO & LIVER HOSPITAL
Kankarbagh Main Road, Patna - 800020          DISCHARGE SUMMARY
Naam: Ramadhar Manjhi        Umar: 44 saal      Purush        Reg No: PGL/26/3360
Bharti: 28/11/2026           Chhutti: 02/12/2026
Referred from: Sadar Aspatal, Gaya (khoon ki ulti ke saath bheja gaya)
Diagnosis: Upper GI bleed due to oesophageal varices; Alcoholic liver cirrhosis
Kya hua tha: Mareez ko 2 din se khoon ki ulti aur kaali potty ho rahi thi. Gaya mein 1 unit
khoon chadha kar yahan refer kiya gaya. Yahan Hb 6.2 tha.
Ilaj: 2 unit PRBC chadhaya gaya. Inj Terlipressin, Inj Ceftriaxone, PPI diya gaya.
Endoscopy mein bade varices mile - Endoscopic variceal ligation (EVL) ki gayi (5 bands), 29/11/2026.
Procedure: Endoscopic variceal ligation (EVL)
Chhutti ke samay: Khoon ki ulti band, Hb 8.4.
Salaah: Sharab bilkul band. Tab Propranolol 20 mg roz, Syp Lactulose raat ko.
Agli visit: 16/12/2026 ko repeat EVL ke liye.
""", name="Ramadhar Manjhi", age=44, gender="male", hosp="Patna Gastro & Liver Hospital", city="Patna",
    adm="2026-11-28", dis="2026-12-02",
    dx=[("Upper GI bleed due to oesophageal varices", None), ("Alcoholic liver cirrhosis", None)],
    proc=["Endoscopic variceal ligation (EVL)"])


def main():
    out = HERE / "gold_hard.jsonl"
    with open(out, "w", encoding="utf-8") as fh:
        for d in sorted(td.DOCS, key=lambda d: d["id"]):
            fh.write(json.dumps(d, ensure_ascii=False) + "\n")
    print(f"wrote {len(td.DOCS)} docs -> {out.name}")


if __name__ == "__main__":
    main()
