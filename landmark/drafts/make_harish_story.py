"""Writes landmark/cases/harish-rana-v-union-of-india-2026/story.json (Hindi, continuous takes).
Approved storyboard: landmark/drafts/harish-rana-hi.md (Manzi, 6 Dec 2026)."""
import json, os

SLUG = "harish-rana-v-union-of-india-2026"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "cases", SLUG, "story.json")

LOOK = ("Warm, gentle Indian documentary realism, soft natural window light at home, cool clean hospital light, amber "
        "courtroom lamps, 35mm cinematic lens, muted earthy tones, tender and dignified, never graphic")
CAST = [
    {"id": "mother", "label": "the mother", "look": "An Indian woman in her late fifties, slim, wheatish-brown skin, grey-streaked black hair in a low bun, small red bindi, simple pale-green cotton saree, tired kind eyes"},
    {"id": "father", "label": "the father", "look": "An Indian man in his early sixties, thin, brown skin, short grey hair, grey stubble, rimless glasses, light-brown half-sleeve shirt"},
    {"id": "son", "label": "the son (the patient)", "look": "An Indian man in his early thirties lying still in bed with his eyes half open, thin face, short black hair, light-blue cotton kurta, a thin feeding tube taped to his cheek"},
    {"id": "doctor", "label": "the senior doctor", "look": "An Indian woman in her fifties, short grey hair, brown skin, white doctor's coat over a maroon blouse, reading glasses"},
    {"id": "judge", "label": "the presiding judge", "look": "A dignified Indian man in his early sixties, brown skin, salt-and-pepper hair, rectangular glasses, black judicial robe with a white band"},
    {"id": "couple", "label": "the elderly couple", "look": "A cheerful Indian couple in their late sixties: the man in a white kurta with a grey moustache, the woman in an orange cotton saree with silver hair"},
]


def sc(id, chapter, narration, scene, cast, cont, duration="6.5 s", sound="Soft room tone"):
    return {"type": "scene", "id": id, "chapter": chapter, "narration": narration, "scene": scene, "cast": cast,
            "speaker": "", "dialogue": "", "sound": sound, "cont": cont, "duration": duration}


def card(id, chapter, narration, c):
    c.setdefault("prop", ""); c.setdefault("stamps", []); c.setdefault("sub", "")
    return {"type": "card", "id": id, "chapter": chapter, "narration": narration, "card": c}


B = [
    # Hook — one continuous take at home
    sc("s01", "Thirteen Years", ["तेरह साल। एक बेटा, जो न बोल सकता है, न किसी को पहचान सकता है।"],
       "A dim, quiet bedroom in a modest Indian home in the evening. Slow push-in: the mother sits on a stool beside the bed and gently wipes the son's forehead with a soft cloth; a bedside lamp glows warmly.",
       ["mother", "son"], False, "6.5 s", "Soft evening room tone, a distant ceiling fan"),
    sc("s02", "Thirteen Years", ["और उसके माँ-बाप, जिन्होंने तेरह साल तक एक दिन भी उसका साथ नहीं छोड़ा।"],
       "The camera drifts slowly to the window where the father stands, tired, looking out at the dusk, then turns his head back towards his wife and son.",
       ["father", "mother", "son"], True, "6.5 s"),
    sc("s03", "Thirteen Years", ["मार्च 2026 में सुप्रीम कोर्ट के सामने एक सवाल था।", "क्या क़ानून इस परिवार को अपने बेटे को सम्मान के साथ जाने देने की इजाज़त दे सकता है?"],
       "Close on the bed: the mother holds her son's hand in both of hers; the father comes and places his hand on her shoulder. They stay still together, eyes moist.",
       ["mother", "father", "son"], True, "8 s"),
    {"type": "professor", "id": "p_intro", "chapter": "Introduction", "line": "नमस्ते! आज बात भारत के पहले passive euthanasia केस की।", "narration": []},
    card("c01", "Introduction", ["ये है Harish Rana बनाम Union of India।", "ये सवाल सिर्फ़ क़ानून के छात्रों का नहीं, हर परिवार का है।"],
         {"style": "title", "heading": "Harish Rana v. Union of India", "items": [
             {"label": "फ़ैसला", "text": "**11 मार्च 2026**"}, {"label": "बेंच", "text": "Justice **J.B. Pardiwala** और Justice **K.V. Viswanathan**"},
             {"label": "सवाल", "text": "क्या **सम्मान से जाने** का अधिकार लागू होगा?"}], "sub": "2026 INSC 222 · Supreme Court of India"}),
    # The accident
    sc("s04", "The Accident", ["20 अगस्त 2013। पंजाब यूनिवर्सिटी में B.Tech के बीस साल के छात्र हरीश राणा अपने paying guest के चौथे फ़्लोर से गिर गए।"],
       "Night exterior of an old four-storey residential building with lit windows and an empty balcony, seen from the street below; a slow tilt down to the quiet road, a scooter parked nearby. Nobody in sight.",
       [], False, "8 s", "Night street ambience, distant traffic, crickets"),
    sc("s05", "The Accident", ["सिर पर गहरी चोट लगी, और वो permanent vegetative state में चले गए।"],
       "A hospital emergency corridor at night: staff in blue scrubs push a stretcher quickly away from the camera down the long corridor and through swinging doors at the far end; the camera stays in this same corridor for the whole shot and ends on the doors swinging shut; cool fluorescent light, motion blur.",
       [], False, "6.5 s", "Hospital corridor bustle, wheels rolling, no clear voices"),
    sc("s06", "The Accident", ["यानी साँस चलती है, आँखें खुलती हैं, पर दिमाग़ कभी वापस होश में नहीं आता।"],
       "Inside an ICU room, a heart monitor glows green beside a bed; the doctor stands at the foot of the bed studying a chart quietly; soft blue light.",
       ["doctor"], False, "6.5 s", "Steady heart monitor beeps, ICU hum"),
    # Thirteen years of care
    sc("s07", "Years of Care", ["हरीश को एक नली से खाना और पानी दिया जाता था।", "इसे कहते हैं Clinically Assisted Nutrition and Hydration, यानी CANH।"],
       "Daylight in the same modest home bedroom years later: the mother carefully pours liquid food into a feeding syringe attached to the son's thin feeding tube while the father holds the bowl.",
       ["mother", "father", "son"], False, "8 s"),
    sc("s08", "Years of Care", ["साल बीतते गए, माँ-बाप बूढ़े होते गए।"],
       "The father sits at a small table by the bed sorting stacks of medicine boxes and thick medical files, rubbing his tired eyes; afternoon light shifts across the wall.",
       ["father", "son"], True, "5 s"),
    sc("s09", "Years of Care", ["उनकी सबसे बड़ी चिंता थी — हमारे बाद इसकी देखभाल कौन करेगा?"],
       "The mother sits on the edge of the bed holding an old framed family photograph without any writing, looking from the photo to her sleeping son, worried.",
       ["mother", "son"], True, "6.5 s"),
    card("c02", "The Legal Road", ["परिवार पहले दिल्ली हाई कोर्ट गया। हाई कोर्ट ने कहा कि हरीश किसी मशीन या ventilator पर नहीं हैं, इसलिए राहत नहीं।",
                                   "अगस्त 2024 में सुप्रीम कोर्ट ने भी तब इजाज़त नहीं दी, पर उत्तर प्रदेश सरकार से इलाज और घर पर देखभाल का ख़र्च उठाने को कहा।",
                                   "फिर परिवार दोबारा सुप्रीम कोर्ट आया।"],
         {"style": "timeline", "heading": "क़ानूनी लड़ाई", "items": [
             {"label": "2013", "text": "हादसा — **permanent vegetative state**"},
             {"label": "2024", "text": "**Delhi High Court**: ventilator पर नहीं, राहत नहीं"},
             {"label": "Aug 2024", "text": "**Supreme Court**: अभी नहीं — UP सरकार इलाज का ख़र्च उठाए"},
             {"label": "2025", "text": "परिवार की **नई अर्ज़ी**"},
             {"label": "Mar 2026", "text": "**फ़ैसला**"}]}),
    sc("s10", "The Legal Road", ["तेरह साल बाद भी, ये परिवार हर सुनवाई में अपने बेटे के लिए खड़ा रहा।"],
       "Daytime outside a grand Indian court building with white columns and wide steps (no signboards): the father and mother slowly climb the steps holding a cloth bag of files.",
       ["father", "mother"], False, "6.5 s", "Outdoor city ambience, pigeons, distant traffic"),
    # The law before this case
    card("c03", "The Law", ["पहले दो शब्द समझिए। Active euthanasia, यानी किसी को दवा देकर जीवन ख़त्म करना, भारत में ग़ैरक़ानूनी है।",
                            "Passive euthanasia, यानी ऐसा इलाज रोकना या हटाना जो सिर्फ़ ज़िंदगी को खींच रहा है, ताकि प्रकृति अपना काम करे।"],
         {"style": "law", "heading": "दो शब्द, बड़ा फ़र्क़", "items": [
             {"label": "Active euthanasia", "text": "दवा देकर जीवन ख़त्म करना — **ग़ैरक़ानूनी**"},
             {"label": "Passive euthanasia", "text": "बेकार इलाज **रोकना या हटाना**, ताकि प्रकृति अपना काम करे"}],
          "stamps": [{"text": "ILLEGAL", "at": "ग़ैरक़ानूनी", "color": "red"}]}),
    card("c04", "The Law", ["2011 में Aruna Shanbaug केस में passive euthanasia को पहली बार सिद्धांत में माना गया।",
                            "2018 में Common Cause केस में पाँच जजों की बेंच ने कहा कि सम्मान से मरने का अधिकार भी Article 21 का हिस्सा है, और living will को मान्यता दी।",
                            "2023 में ये प्रक्रिया आसान की गई। लेकिन आठ साल तक ये गाइडलाइन्स किसी एक केस में पूरी तरह लागू ही नहीं हुईं।"],
         {"style": "timeline", "heading": "इस केस से पहले", "items": [
             {"label": "2011", "text": "**Aruna Shanbaug** — passive euthanasia सिद्धांत में माना"},
             {"label": "2018", "text": "**Common Cause** — सम्मान से मरना भी **Article 21**"},
             {"label": "2023", "text": "**Common Cause** — living will की प्रक्रिया आसान"},
             {"label": "2026", "text": "**Harish Rana** — पहली बार पूरी तरह लागू"}]}),
    # Medical boards — one take
    sc("s11", "Two Medical Boards", ["सुप्रीम कोर्ट ने दो medical boards बनाए — पहला ग़ाज़ियाबाद में, दूसरा AIIMS दिल्ली के विशेषज्ञों का।"],
       "A hospital meeting room: the doctor and three other Indian doctors in white coats sit around a table studying brain scans on a lightbox, serious and quiet.",
       ["doctor"], False, "8 s", "Quiet meeting room, papers rustling"),
    sc("s12", "Two Medical Boards", ["दोनों का निष्कर्ष एक ही था — इलाज जारी रखना हरीश के best interest में नहीं है।"],
       "The doctor slowly takes off her reading glasses, looks at her colleagues, and they nod gravely; she closes the thick report file.",
       ["doctor"], True, "6.5 s"),
    # The judgment — one take in court
    sc("s13", "The Judgment", ["11 मार्च 2026 को जस्टिस पारदीवाला और जस्टिस विश्वनाथन की बेंच ने फ़ैसला सुनाया।"],
       "A grand Supreme Court courtroom with carved wooden panelling and amber lamps; slow push-in towards the bench where the presiding judge reads quietly from the judgment.",
       ["judge"], False, "6.5 s", "Hushed courtroom, pages turning"),
    sc("s14", "The Judgment", ["अदालत में सन्नाटा था।"],
       "The camera turns slowly to the front row of the courtroom where the mother and father sit holding each other's hands, listening anxiously.",
       ["mother", "father"], True, "5 s"),
    card("c05", "The Judgment", ["फ़ैसले की शुरुआत Henry Ward Beecher की एक पंक्ति से होती है।"],
         {"style": "quote", "heading": "God asks no man whether he will accept life.", "items": [
             {"label": "शुरुआत", "text": "फ़ैसला एक **सवाल** से खुलता है: ज़िंदगी और उसकी गरिमा"}],
          "prop": "JUDGMENT", "sub": "Justice J.B. Pardiwala's judgment opens with Henry Ward Beecher"}),
    card("c06", "The Judgment", ["कोर्ट ने कहा — नली से दिया जाने वाला खाना सिर्फ़ खाना नहीं, एक medical treatment है, इसलिए medical board उसे हटाने का फ़ैसला ले सकता है।",
                                 "best interest का मतलब सिर्फ़ मेडिकल रिपोर्ट नहीं — ये भी देखा जाएगा कि मरीज़ ख़ुद क्या चाहता।",
                                 "ज़िंदगी बचाने की धारणा मज़बूत है, पर पूर्ण नहीं।",
                                 "और इलाज हटाने का मतलब मरीज़ को छोड़ देना नहीं है।"],
         {"style": "holding", "heading": "सुप्रीम कोर्ट ने क्या कहा", "items": [
             {"label": "CANH", "text": "नली से खाना **medical treatment** है"},
             {"label": "Best interests", "text": "मेडिकल तथ्य + **मरीज़ ख़ुद क्या चाहता**"},
             {"label": "जीवन की धारणा", "text": "मज़बूत, पर **पूर्ण नहीं**"},
             {"label": "Palliative care", "text": "इलाज हटाना **छोड़ देना नहीं** है"}]}),
    # Palliative care — one take
    sc("s15", "Not Abandonment", ["हरीश को AIIMS के palliative care में रखा जाएगा, ताकि उन्हें कोई दर्द न हो और उनकी गरिमा बनी रहे।"],
       "A calm, sunlit hospital palliative-care room with white curtains: a nurse gently adjusts the son's pillow while the mother sits beside the bed.",
       ["son", "mother"], False, "8 s", "Calm hospital room, soft birdsong outside"),
    sc("s16", "Not Abandonment", ["जस्टिस विश्वनाथन ने एक संस्कृत सुभाषित याद दिलाया — चिता तो मरे हुए को जलाती है, पर चिंता जीते-जी इंसान को जलाती है।"],
       "The father enters quietly, sits beside the mother and puts his arm around her; both look at their son with calm, sad acceptance.",
       ["father", "mother", "son"], True, "8 s"),
    card("c07", "Why It Matters", ["ये भारत का पहला केस है जिसमें ये गाइडलाइन्स पूरी तरह लागू हुईं, और अब ये पूरे देश में लागू होंगी।",
                                   "अस्पताल मजिस्ट्रेट को सूचना देंगे, और ज़िले के CMO डॉक्टरों का पैनल तैयार रखेंगे।",
                                   "कोर्ट ने इन गाइडलाइन्स को एक temporary constitutional bridge कहा — जब तक संसद क़ानून नहीं बनाती।"],
         {"style": "law", "heading": "ये फ़ैसला क्यों बड़ा है", "items": [
             {"label": "पहली बार", "text": "Common Cause गाइडलाइन्स **पूरी तरह लागू**"},
             {"label": "पूरा देश", "text": "गाइडलाइन्स **pan-India** लागू"},
             {"label": "प्रक्रिया", "text": "अस्पताल **मजिस्ट्रेट** को सूचना देंगे, CMO पैनल बनाएँगे"},
             {"label": "संसद", "text": "**end-of-life law** बनाने की अपील"}],
          "stamps": [{"text": "FIRST TIME", "at": "पूरी तरह", "color": "green"}]}),
    # Living will — one take
    sc("s17", "For Every Family", ["अब बात हम सबकी। अगर आप नहीं चाहते कि एक दिन आपके परिवार को इस सवाल का बोझ उठाना पड़े।"],
       "A bright, warm dining room in an Indian home: the elderly couple sit at the table with a few printed pages and a pen, reading the pages together and sharing quiet, warm smiles with closed lips; nobody talks, their lips stay closed.",
       ["couple"], False, "6.5 s", "Warm home ambience, birds outside"),
    sc("s18", "For Every Family", ["तो आप आज ही फ़ैसला कर सकते हैं — एक living will बनाकर।"],
       "The elderly man signs the page while two neighbours sit across the table watching as witnesses; a middle-aged notary in a plain white civilian shirt (no uniform, no badges, no tie) presses a rubber stamp on the page. Everyone keeps their lips closed; nobody talks. No readable text on any paper.",
       ["couple"], True, "5 s"),
    sc("s19", "For Every Family", ["और उसकी कॉपी अपने परिवार और डॉक्टर को दीजिए।"],
       "The elderly woman hands a folded copy of the document to their grown-up daughter in a green salwar kameez, who hugs them both warmly; the witnesses and the notary stay seated quietly in the background. Lips closed, nobody talks.",
       ["couple"], True, "5 s"),
    card("c08", "For Every Family", ["Living will बनाने के पाँच क़दम।", "लिखिए कि आप कौनसा इलाज चाहते हैं या नहीं चाहते, किसी अपने को guardian बनाइए, दो गवाहों के सामने साइन कीजिए, notary या gazetted officer से attest करवाइए, और कॉपी परिवार और डॉक्टर को दीजिए।",
                                     "आप living will बनाएँगे या नहीं? कमेंट में ज़रूर बताइए।"],
         {"style": "exam", "heading": "Living will — 5 क़दम", "items": [
             {"label": "1", "text": "कौनसा इलाज **चाहिए / नहीं चाहिए** — लिखिए"},
             {"label": "2", "text": "किसी अपने को **guardian** बनाइए"},
             {"label": "3", "text": "**दो गवाहों** के सामने साइन"},
             {"label": "4", "text": "**Notary** या **gazetted officer** से attest"},
             {"label": "5", "text": "कॉपी **परिवार और डॉक्टर** को"}]}),
    {"type": "professor", "id": "p_outro", "chapter": "Closing", "line": "संविधान ज़िंदगी को सम्मान देता है, और उसके आख़िरी पल को भी।", "narration": []},
]


# Spoken forms for the cloned voice (Chatterbox reads English words and digits badly in Hindi): narration only,
# the cards keep the English terms.
SAY = [("11 मार्च 2026", "ग्यारह मार्च दो हज़ार छब्बीस"), ("मार्च 2026", "मार्च दो हज़ार छब्बीस"),
       ("20 अगस्त 2013", "बीस अगस्त दो हज़ार तेरह"), ("अगस्त 2024", "अगस्त दो हज़ार चौबीस"),
       ("2011", "दो हज़ार ग्यारह"), ("2018", "दो हज़ार अठारह"), ("2023", "दो हज़ार तेईस"),
       ("Harish Rana बनाम Union of India", "हरीश राणा बनाम यूनियन ऑफ़ इंडिया"), ("B.Tech", "बी टेक"),
       ("paying guest", "पेइंग गेस्ट"), ("permanent vegetative state", "परमानेंट वेजिटेटिव स्टेट"),
       ("Clinically Assisted Nutrition and Hydration", "क्लिनिकली असिस्टेड न्यूट्रिशन एंड हाइड्रेशन"),
       ("CANH", "कैन"), ("ventilator", "वेंटिलेटर"), ("Active euthanasia", "एक्टिव यूथेनेशिया"),
       ("Passive euthanasia", "पैसिव यूथेनेशिया"), ("passive euthanasia", "पैसिव यूथेनेशिया"),
       ("Aruna Shanbaug", "अरुणा शानबाग"), ("Common Cause", "कॉमन कॉज़"), ("Article 21", "आर्टिकल इक्कीस"),
       ("living will", "लिविंग विल"), ("Living will", "लिविंग विल"), ("medical boards", "मेडिकल बोर्ड"),
       ("medical board", "मेडिकल बोर्ड"), ("medical treatment", "मेडिकल ट्रीटमेंट"), ("AIIMS", "एम्स"),
       ("best interest", "बेस्ट इंटरेस्ट"), ("palliative care", "पैलिएटिव केयर"), ("CMO", "सी एम ओ"),
       ("temporary constitutional bridge", "टेम्पररी कॉन्स्टिट्यूशनल ब्रिज"), ("Henry Ward Beecher", "हेनरी वार्ड बीचर"),
       ("notary", "नोटरी"), ("gazetted officer", "गज़ेटेड ऑफ़िसर"), ("guardian", "गार्डियन"), ("attest", "अटेस्ट")]


def spoken(t):
    for a, b in SAY:
        t = t.replace(a, b)
    return t


for b in B:
    b["narration"] = [spoken(x) for x in b.get("narration", [])]

story = {
    "slug": SLUG, "language": "hindi", "continuous": True, "voice_engine": "chatterbox_mtl",
    # checked by ear with Whisper large-v3 on 6 Dec (medium misspelt them): spoken right
    "voice_checked": ["मार्च दो हज़ार छब्बीस में सुप्रीम कोर्ट के सामने एक सवाल था।", "इसे कहते हैं क्लिनिकली असिस्टेड न्यूट्रिशन एंड हाइड्रेशन, यानी कैन।", "ज़िंदगी बचाने की धारणा मज़बूत है, पर पूर्ण नहीं।", "लिविंग विल बनाने के पाँच क़दम।"],
    "case": "Harish Rana v. Union of India (2026)", "citation": "2026 INSC 222", "year": 2026,
    "court": "Supreme Court of India", "bench": "Justices J.B. Pardiwala and K.V. Viswanathan",
    "subject": "Constitutional Law", "topic": "Passive euthanasia and the right to die with dignity under Article 21",
    "principle": "Clinically assisted nutrition and hydration is medical treatment; it may be withdrawn in the patient's best interests under the Common Cause framework, with palliative care, not abandonment.",
    "look": LOOK, "cast": CAST, "beats": B,
    "thumbnail": {"scene": "s03", "text": "13 साल बाद… इजाज़त"},
    "shorts": [{"title": "भारत का पहला Passive Euthanasia फ़ैसला", "start": "s13", "end": "c06"}],
    "title": "Harish Rana v. Union of India (2026) | भारत का पहला Passive Euthanasia फ़ैसला | Article 21 | Living Will",
    "summary": "13 साल से permanent vegetative state में रहे हरीश राणा के माता-पिता की अर्ज़ी पर सुप्रीम कोर्ट ने 11 मार्च 2026 को पहली बार passive euthanasia की इजाज़त दी। जानिए CANH, best interests, Common Cause गाइडलाइन्स और living will बनाने का तरीक़ा — आसान हिंदी में।",
    "tags": ["Harish Rana", "passive euthanasia", "right to die with dignity", "Article 21", "Common Cause", "living will", "Supreme Court 2026", "euthanasia India", "Aruna Shanbaug", "The LLB Guide", "हिंदी", "इच्छा मृत्यु"],
    "pinned_comment": "आप living will बनाएँगे या नहीं? कमेंट में बताइए 👇",
    "check": ["Judgment date 11 March 2026; citation 2026 INSC 222; bench Pardiwala J (judgment) and Viswanathan J (concurring)",
              "Accident 20 August 2013; B.Tech student, Panjab University; fell from the 4th floor of his PG",
              "Delhi HC refused (not on mechanical life support); SC Aug 2024 declined and directed UP government to bear expenses and home care",
              "Medical boards: primary Ghaziabad, secondary AIIMS New Delhi; both: continuing treatment not in best interests",
              "Holdings: CANH is medical treatment; best interests includes what the patient would have wanted; presumption for life not absolute; palliative care at AIIMS; pan-India; JMFC intimation; CMO panels; legislation urged; 'temporary constitutional bridge'",
              "Living will 2023: two witnesses + notary or gazetted officer"],
    "approved": False,
}
# When each card point should appear: a phrase from that card's narration (the Professor says it -> the point comes in)
SAYCUE = {
    "c01": ["हरीश राणा", "यूनियन ऑफ़ इंडिया", "ये सवाल"],
    "c02": ["परिवार पहले", "हाई कोर्ट ने कहा", "अगस्त", "दोबारा", "दोबारा सुप्रीम कोर्ट आया"],
    "c03": ["एक्टिव यूथेनेशिया", "पैसिव यूथेनेशिया"],
    "c04": ["ग्यारह", "अठारह", "तेईस", "पूरी तरह लागू"],
    "c05": ["शुरुआत"],
    "c06": ["नली से", "बेस्ट इंटरेस्ट", "ज़िंदगी बचाने", "छोड़ देना"],
    "c07": ["पहला केस", "पूरे देश", "मजिस्ट्रेट", "संसद"],
    "c08": ["लिखिए", "गार्डियन", "दो गवाहों", "नोटरी", "कॉपी परिवार"],
}
for b in B:
    for it, say in zip((b.get("card") or {}).get("items", []), SAYCUE.get(b["id"], [])):
        it["say"] = say
os.makedirs(os.path.dirname(OUT), exist_ok=True)
json.dump(story, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(OUT, len(B), "beats,", sum(1 for b in B if b["type"] == "scene"), "scenes")
