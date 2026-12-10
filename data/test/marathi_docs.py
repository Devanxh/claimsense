#!/usr/bin/env python3
"""Marathi test documents (m01-m08), written by hand outside the data pipeline.

Conventions as in test_docs.py: names, hospitals, cities and line-item descriptions as written (titles such as
श्री./सौ./कु./चि. dropped), diagnoses and procedures in English, ICD-10 only when written, Devanagari digits read
as numbers. All people, hospitals, insurers and numbers are fictional.

  python3 data/test/marathi_docs.py   -> writes gold_marathi.jsonl
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import test_docs as td  # noqa: E402

td.DOCS.clear()
add = td.add

add("m01", "mr", "hospital_bill", """
श्री गणेश हॉस्पिटल, राजारामपुरी, कोल्हापूर
आंतररुग्ण अंतिम बिल
बिल क्रमांक: SGH/IP/2611/0442                दिनांक: १५/११/२०२६
रुग्णाचे नाव: श्री. दत्तात्रय शंकर माने       वय: ६७ वर्षे      लिंग: पुरुष
दाखल दिनांक: ११/११/२०२६                    डिस्चार्ज दिनांक: १५/११/२०२६
निदान: न्यूमोनिया (Community acquired pneumonia)

तपशील                                         रक्कम (₹)
खोली भाडे (४ दिवस × २,५००)                    १०,०००
डॉक्टर तपासणी शुल्क                             ४,०००
औषधे व इंजेक्शन                                १२,६५०
प्रयोगशाळा तपासण्या                             ५,२००
छातीचा एक्स-रे                                    ८००
एकूण                                          ३२,६५०
सवलत                                           १,६५०
देय रक्कम                                      ३१,०००
""", name="दत्तात्रय शंकर माने", age=67, gender="male", hosp="श्री गणेश हॉस्पिटल", city="कोल्हापूर",
    adm="2026-11-11", dis="2026-11-15", dx=[("Community acquired pneumonia", None)],
    items=[("खोली भाडे", "room", 4, 10000), ("डॉक्टर तपासणी शुल्क", "consultation", None, 4000),
           ("औषधे व इंजेक्शन", "pharmacy", None, 12650), ("प्रयोगशाळा तपासण्या", "investigation", None, 5200),
           ("छातीचा एक्स-रे", "investigation", None, 800)],
    total=32650, disc=1650, net=31000)

add("m02", "mr", "discharge_summary", """
वारणा मल्टीस्पेशालिटी रुग्णालय, सांगली
डिस्चार्ज सारांश
रुग्णाचे नाव: सौ. मंगल विठ्ठल जाधव        वय: ४८        स्त्री
आयपी क्रमांक: WMR/26/3381
दाखल: ०२/१२/२०२६          डिस्चार्ज: ०६/१२/२०२६
मुख्य निदान: पित्ताशयातील खडे व पित्ताशयाचा तीव्र दाह (Cholelithiasis with acute cholecystitis) - K80.00
इतर आजार: उच्च रक्तदाब (Hypertension) - गेल्या ५ वर्षांपासून औषधे चालू आहेत.
शस्त्रक्रिया: दिनांक ०३/१२/२०२६ रोजी लॅप्रोस्कोपिक पद्धतीने पित्ताशय काढण्यात आले (Laparoscopic cholecystectomy).
शस्त्रक्रियेनंतर रुग्णाची प्रकृती स्थिर आहे. जखम कोरडी आहे. रुग्णाला घरी सोडण्यात येत आहे.
पुढील तपासणी: ७ दिवसांनी, टाके काढण्यासाठी.
""", name="मंगल विठ्ठल जाधव", age=48, gender="female", hosp="वारणा मल्टीस्पेशालिटी रुग्णालय", city="सांगली",
    adm="2026-12-02", dis="2026-12-06",
    dx=[("Cholelithiasis with acute cholecystitis", "K80.00"), ("Hypertension", None)],
    proc=["Laparoscopic cholecystectomy"])

add("m03", "mr", "pharmacy_bill", """
ओंकार मेडिकल अँड जनरल स्टोअर्स
कॉलेज रोड, नाशिक                       परवाना क्र.: NSK/20B/4471
बिल नं: ३३१८                           तारीख: २२/११/२०२६
रुग्ण: श्री. अनिल भोसले                 डॉक्टर: डॉ. एस. के. देशपांडे
औषध                          नग        रक्कम
Tab Metformin 500             30          ९०.००
Tab Glimepiride 2mg           30         २१०.००
Tab Atorvastatin 10           15         १३५.००
Insulin Glargine pen           1         ७८०.००
                        एकूण          १,२१५.००
                        सूट              १२१.००
                        देय           १,०९४.००
औषधे वेळेवर घ्यावीत. धन्यवाद!
""", name="अनिल भोसले", gender="male", hosp="ओंकार मेडिकल अँड जनरल स्टोअर्स", city="नाशिक",
    items=[("Tab Metformin 500", "pharmacy", 30, 90), ("Tab Glimepiride 2mg", "pharmacy", 30, 210),
           ("Tab Atorvastatin 10", "pharmacy", 15, 135), ("Insulin Glargine pen", "pharmacy", 1, 780)],
    total=1215, disc=121, net=1094)

add("m04", "mr", "lab_report", """
आरोग्यम पॅथॉलॉजी लॅबोरेटरी, सात रस्ता, सोलापूर
रुग्णाचे नाव: कु. स्नेहा गायकवाड          वय/लिंग: २२ / स्त्री
नमुना घेतल्याची तारीख: ०९/१२/२०२६       संदर्भ: डॉ. आर. पी. कुलकर्णी
तपासणी                    निकाल            संदर्भ मूल्य
CBC
  हिमोग्लोबिन             ८.४ g/dL          १२ - १५
  MCV                     ६८ fL             ८० - १००
सीरम फेरिटिन              ६ ng/mL           १५ - १५०
अभिप्राय: लोहाच्या कमतरतेमुळे होणारा रक्तक्षय (Iron deficiency anaemia) असण्याची शक्यता आहे. डॉक्टरांचा सल्ला घ्यावा.
शुल्क: CBC ₹३००, सीरम फेरिटिन ₹६५०, एकूण ₹९५०
""", name="स्नेहा गायकवाड", age=22, gender="female", hosp="आरोग्यम पॅथॉलॉजी लॅबोरेटरी", city="सोलापूर",
    dx=[("Probable iron deficiency anaemia", None)],
    items=[("CBC", "investigation", None, 300), ("सीरम फेरिटिन", "investigation", None, 650)],
    total=950)

add("m05", "mr", "claim_form", """
आरोग्य विमा दावा अर्ज (प्रतिपूर्ती)
विमा कंपनी: देवगिरी हेल्थ इन्शुरन्स कंपनी लि.
पॉलिसी क्रमांक: DHI/IND/2026/447120
विमाधारकाचे नाव: रमेश बाबूराव शिंदे
रुग्णाचे नाव: सौ. सविता रमेश शिंदे        नाते: पत्नी        वय: ५५
रुग्णालयाचे नाव व पत्ता: जीवनदीप हॉस्पिटल, स्टेशन रोड, जळगाव
दाखल दिनांक: १४/११/२०२६           डिस्चार्ज दिनांक: १९/११/२०२६
आजाराचे निदान: उजव्या गुडघ्याचा संधिवात (Osteoarthritis of right knee)
केलेली शस्त्रक्रिया: उजव्या गुडघ्याचे प्रत्यारोपण (Total knee replacement, right)
दाव्याची रक्कम:
    रुग्णालय बिल ..................... ₹ २,१८,५००
    दाखल होण्यापूर्वीचा खर्च .......... ₹ ६,२००
    डिस्चार्जनंतरचा खर्च .............. ₹ ३,८००
    एकूण दावा ....................... ₹ २,२८,५००
मागील दावा क्रमांक (२०२५): DHI/CL/25/00931 (मोतीबिंदू शस्त्रक्रिया)
वरील माहिती खरी आहे.       स्वाक्षरी: र. बा. शिंदे        ठिकाण: पुणे
""", name="सविता रमेश शिंदे", age=55, gender="female", hosp="जीवनदीप हॉस्पिटल", city="जळगाव",
    policy="DHI/IND/2026/447120", adm="2026-11-14", dis="2026-11-19",
    dx=[("Osteoarthritis of right knee", None)], proc=["Total knee replacement, right"],
    items=[("रुग्णालय बिल", "other", None, 218500), ("दाखल होण्यापूर्वीचा खर्च", "other", None, 6200),
           ("डिस्चार्जनंतरचा खर्च", "other", None, 3800)],
    total=228500)

add("m06", "mr", "hospital_bill", """
संजीवनी किडनी केअर सेंटर, अमरावती
पावती क्रमांक: SKC/2026/7781                    दिनांक: ०५/१२/२०२६
रुग्णाचे नाव: श्री. प्रकाश वानखडे        वय: ५९        पुरुष
निदान: मूत्रपिंडाचा दीर्घकालीन आजार (Chronic kidney disease stage 5)
तपशील                                               रक्कम
डायलिसिस सत्र (हिमोडायलिसिस) - २ सत्रे × ₹ २,२००      ₹ ४,४००
डायलायझर व ट्युबिंग                                  ₹ १,८५०
इरिथ्रोपोएटिन इंजेक्शन                                 ₹ १,२००
एकूण                                                 ₹ ७,४५०
पुढील डायलिसिस: सोमवार व गुरुवार.
""", name="प्रकाश वानखडे", age=59, gender="male", hosp="संजीवनी किडनी केअर सेंटर", city="अमरावती",
    dx=[("Chronic kidney disease stage 5", None)], proc=["Haemodialysis"],
    items=[("डायलिसिस सत्र (हिमोडायलिसिस)", "procedure", 2, 4400), ("डायलायझर व ट्युबिंग", "consumables", None, 1850),
           ("इरिथ्रोपोएटिन इंजेक्शन", "pharmacy", None, 1200)],
    total=7450)

add("m07", "mr", "discharge_summary", """
बालाजी बाल रुग्णालय, औसा रोड, लातूर
डिस्चार्ज कार्ड
बाळाचे नाव: चि. आरव संदीप कदम        वय: ३ वर्षे        लिंग: मुलगा
दाखल: २५/११/२०२६          सुट्टी: २८/११/२०२६
निदान: तीव्र जुलाब व मध्यम निर्जलीकरण (Acute gastroenteritis with moderate dehydration)
उपचार: शिरेतून सलाईन (IV fluids), ORS, झिंक.
पालकांना सूचना: मुलाला उकळलेले पाणी द्यावे. ताप आल्यास त्वरित दवाखान्यात आणावे.
बिल: एकूण ₹ १४,३०० (आगाऊ जमा ₹ १०,०००, उर्वरित ₹ ४,३००)
""", name="आरव संदीप कदम", age=3, gender="male", hosp="बालाजी बाल रुग्णालय", city="लातूर",
    adm="2026-11-25", dis="2026-11-28", dx=[("Acute gastroenteritis with moderate dehydration", None)],
    total=14300)

add("m08", "mr", "other", """
डॉ. मेधा जोशी क्लिनिक, मारुती मंदिर जवळ, रत्नागिरी
वैद्यकीय प्रमाणपत्र
प्रमाणित करण्यात येते की श्री. संजय गोविंद सावंत, वय ४४ वर्षे, यांना दिनांक ०१/१२/२०२६ पासून
विषमज्वर (Typhoid fever) झाला असून ते माझ्या उपचाराखाली आहेत. त्यांना ७ दिवस पूर्ण विश्रांतीचा
सल्ला देण्यात आला आहे. ते दिनांक ०८/१२/२०२६ पासून कामावर रुजू होऊ शकतात.
सही व शिक्का
""", name="संजय गोविंद सावंत", age=44, gender="male", hosp="डॉ. मेधा जोशी क्लिनिक", city="रत्नागिरी",
    dx=[("Typhoid fever", None)])


def main():
    out = HERE / "gold_marathi.jsonl"
    with open(out, "w", encoding="utf-8") as fh:
        for d in sorted(td.DOCS, key=lambda d: d["id"]):
            fh.write(json.dumps(d, ensure_ascii=False) + "\n")
    print(f"wrote {len(td.DOCS)} docs -> {out.name}")


if __name__ == "__main__":
    main()
