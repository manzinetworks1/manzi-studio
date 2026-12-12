"""Writes landmark/cases/kanoonan-sahi-ya-galat-1/story.json (Hindi, continuous takes, for everyone).
Approved storyboard: landmark/drafts/sahi-ya-galat-1.md (Manzi, 9 Dec 2026).
Each situation is one continuous take of 3 pieces: set-up (Professor narrates) -> the one spoken line -> a silent
reaction (Professor asks the question), then a "सही या गलत?" card with a 3-2-1 count, then the verdict card."""
import json, os

SLUG = "kanoonan-sahi-ya-galat-1"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "cases", SLUG, "story.json")

LOOK = ("Bright, warm Indian slice-of-life realism, natural daylight and warm evening lamps, everyday Indian city "
        "places, 35mm cinematic lens, gentle colours, light and relatable, a little humour in the reactions")
RAHUL = ("An Indian man aged 28, slim build, wheatish-brown skin, short neat black hair with a side parting, thin black "
         "moustache, clean-shaven chin, round friendly face, blue-and-white checked half-sleeve shirt, dark-grey trousers")
CAST = [
    {"id": "rahul", "label": "Rahul", "look": RAHUL},
    {"id": "friend", "label": "Rahul's friend", "look": "An Indian man aged 29, stocky, dark-brown skin, short curly hair, full trimmed beard, plain maroon T-shirt"},
    {"id": "waiter", "label": "the waiter", "look": "An Indian man in his forties, thin, brown skin, neat grey-streaked hair, white shirt with a black waistcoat and bow tie"},
    {"id": "shopkeeper", "label": "the shopkeeper", "look": "A plump Indian man in his fifties, brown skin, balding with a grey fringe, thick black moustache, cream kurta, a small tilak on his forehead"},
    {"id": "waiter2", "label": "the restaurant waiter", "look": "A young Indian woman in her twenties, brown skin, hair in a neat bun, black restaurant uniform with a white apron"},
    {"id": "hr", "label": "the HR executive", "look": "An Indian woman in her early thirties, wheatish skin, shoulder-length straight hair, rectangular glasses, navy formal blazer over a white top, ID lanyard with a blank card"},
    {"id": "landlord", "label": "the landlord", "look": "An Indian man in his early sixties, brown skin, white hair, thick white moustache, round glasses, white kurta-pyjama with a grey sleeveless sweater"},
    {"id": "dealer", "label": "the electronics shopkeeper", "look": "An Indian man in his late thirties, lean, brown skin, slicked-back black hair, light-blue shirt with sleeves rolled up, a gold watch"},
]
QUIET = "Lips closed, nobody talks."


def sc(id, chapter, narration, scene, cast, cont, duration="6.5 s", sound="Soft room tone", speaker="", line=""):
    return {"type": "scene", "id": id, "chapter": chapter, "narration": narration, "scene": scene, "cast": cast,
            "speaker": speaker, "dialogue": line, "sound": sound, "cont": cont, "duration": duration}


def card(id, chapter, narration, c):
    c.setdefault("prop", ""); c.setdefault("stamps", []); c.setdefault("sub", "")
    return {"type": "card", "id": id, "chapter": chapter, "narration": narration, "card": c}


def ask(id, n, chapter, what, first=False):
    """The pause before the answer: big question + the situation in one line, the Professor counts down."""
    nar = (["रुकिए। सोचिए, और कमेंट में लिखिए: सही या गलत।", "तीन, दो, एक।"] if first
           else ["आपका जवाब क्या है? कमेंट में लिखिए।", "तीन, दो, एक।"])
    return card(id, chapter, nar, {"style": "chapter", "heading": "सही या गलत?", "sub": f"स्थिति {n}: {what}"})


def verdict(id, chapter, ok, heading, narration, items, cues):
    c = {"style": "law", "heading": heading, "items": items,
         "stamps": [{"text": "सही" if ok else "गलत", "at": "जवाब है", "color": "green" if ok else "red"}]}
    b = card(id, chapter, narration, c)
    for it, say in zip(items, cues):
        it["say"] = say
    return b


B = [
    # Cold open — Rahul's week, one quiet take at home
    sc("s01", "राहुल का हफ़्ता", ["रोज़ हमारे साथ ऐसी बातें होती हैं, जिन पर हम चुप रह जाते हैं।"],
       "Evening in a small rented one-room flat in an Indian city: Rahul sits on the edge of his bed with a heap of crumpled paper bills and receipts beside him, picks one up, frowns and scratches his head. " + QUIET,
       ["rahul"], False, "6.5 s", "Quiet room tone, a ceiling fan, distant traffic"),
    sc("s02", "राहुल का हफ़्ता", ["पर इनमें से कौन-सी बात क़ानूनन सही है, और कौन-सी गलत?"],
       "Rahul drops the bills on the bed, leans back against the wall and stares up at the ceiling, puzzled, his lips pressed together the whole time. " + QUIET,
       ["rahul"], True, "5 s"),
    card("c00", "राहुल का हफ़्ता", ["आज इसी पर एक खेल खेलते हैं।"],
         {"style": "chapter", "heading": "कानूनन सही या गलत?", "sub": "भाग 1 · रोज़ की 6 स्थितियाँ"}),
    {"type": "professor", "id": "p_intro", "chapter": "खेल के नियम", "line": "नमस्ते! आज खेलते हैं, कानूनन सही या गलत।", "narration": []},
    card("c01", "खेल के नियम", ["हर सीन के बाद रुकिए, सोचिए, और कमेंट में लिखिए कि आपके हिसाब से ये सही है या गलत।",
                             "फिर जवाब और क़ानून देखिए। और आख़िर में अपना स्कोर ज़रूर बताइए।"],
         {"style": "exam", "heading": "खेल के नियम", "items": [
             {"label": "1", "text": "**सीन** देखिए", "say": "हर सीन"},
             {"label": "2", "text": "**रुकिए** और सोचिए", "say": "रुकिए"},
             {"label": "3", "text": "कमेंट में लिखिए: **सही या गलत**", "say": "कमेंट में"},
             {"label": "4", "text": "**जवाब** और क़ानून देखिए", "say": "जवाब"},
             {"label": "5", "text": "आख़िर में **स्कोर** बताइए", "say": "स्कोर"}]}),

    # 1. Service charge
    sc("s03", "सर्विस चार्ज", ["पहली स्थिति। राहुल दोस्त के साथ डिनर पर है।"],
       "A quiet, almost empty Indian restaurant late at night, filmed from a corner booth close to the table with a wall behind the camera; only two other diners sit far away in the background and nobody walks around: Rahul and his friend sit at a table with empty plates, smiling; the waiter walks up from the side and places a closed black bill folder on the table. Nobody speaks.",
       ["rahul", "friend", "waiter"], False, "6.5 s", "Quiet restaurant late at night, soft cutlery clinks"),
    sc("s04", "सर्विस चार्ज", [],
       "Close-up from behind Rahul's shoulder in the same quiet restaurant: the waiter, standing by the table, leans slightly towards Rahul and says his line politely, then stays still. Nobody else moves; the background is calm.",
       ["waiter", "rahul"], False, "5 s", "Restaurant murmur", "waiter", "सर, सर्विस चार्ज बिल में जुड़ा है।"),
    sc("s05", "सर्विस चार्ज", ["बिल में सर्विस चार्ज पहले से जुड़ा है। क्या रेस्टोरेंट ऐसा कर सकता है?"],
       "Rahul opens the bill folder, reads it, then looks up at his friend with raised eyebrows; the friend shrugs; the waiter waits quietly beside the table; nobody walks in front of the camera. " + QUIET,
       ["rahul", "friend", "waiter"], True, "5 s", "Restaurant murmur"),
    ask("q1", 1, "सर्विस चार्ज", "रेस्टोरेंट ने बिल में ख़ुद सर्विस चार्ज जोड़ दिया", first=True),
    verdict("v1", "सर्विस चार्ज", False, "सर्विस चार्ज: ज़बरदस्ती नहीं",
            ["जवाब है: गलत।", "सीसीपीए की गाइडलाइन्स के मुताबिक़ कोई भी रेस्टोरेंट बिल में अपने आप सर्विस चार्ज नहीं जोड़ सकता।",
             "मार्च दो हज़ार पच्चीस में दिल्ली हाई कोर्ट ने कहा, सर्विस चार्ज देना आपकी मर्ज़ी है।",
             "रेस्टोरेंट्स की अपील चल रही है, पर कोर्ट ने कोई रोक नहीं लगाई, इसलिए ये नियम लागू है।",
             "सर्विस चार्ज हटाने को कहिए, और न मानें तो नेशनल कंज़्यूमर हेल्पलाइन, एक, नौ, एक, पाँच, पर शिकायत कीजिए।"],
            [{"label": "CCPA गाइडलाइन्स (2022)", "text": "बिल में **अपने आप** सर्विस चार्ज नहीं"},
             {"label": "दिल्ली हाई कोर्ट (2025)", "text": "सर्विस चार्ज **आपकी मर्ज़ी**"},
             {"label": "अपील", "text": "चल रही है, पर **कोई रोक नहीं**"},
             {"label": "क्या करें", "text": "हटवाइए · हेल्पलाइन **1915**"}],
            ["गाइडलाइन्स", "दिल्ली हाई कोर्ट", "अपील", "हेल्पलाइन"]),

    # 2. Cold drink above MRP at a shop
    sc("s06", "MRP से ज़्यादा", ["दूसरी स्थिति। गर्मी की दोपहर, राहुल को प्यास लगी है।"],
       "A hot, sunny afternoon at a small Indian roadside shop with a glass-door drinks fridge, Rahul's face clearly visible in three-quarter view (his thin black moustache, clean-shaven chin and short side-parted hair): Rahul wipes his forehead and points at the fridge; the shopkeeper takes out a cold plain unbranded glass bottle of soft drink and hands it to him. Nobody speaks.",
       ["rahul", "shopkeeper"], False, "6.5 s", "Street ambience, scooters passing, heat"),
    sc("s07", "MRP से ज़्यादा", [],
       "The shopkeeper, behind his counter, holds out his palm for the money and says his line with a cheeky smile.",
       ["shopkeeper", "rahul"], True, "5 s", "Street ambience", "shopkeeper", "ठंडी चाहिए तो पाँच रुपये ज़्यादा।"),
    sc("s08", "MRP से ज़्यादा", ["बोतल पर लिखी एम आर पी से पाँच रुपये ज़्यादा। ठंडा करने के नाम पर। क्या ये चल सकता है?"],
       "Rahul turns the cold bottle in his hand, looks at its label closely, then looks back at the shopkeeper with narrowed eyes. " + QUIET,
       ["rahul", "shopkeeper"], True, "5 s", "Street ambience"),
    ask("q2", 2, "MRP से ज़्यादा", "दुकानदार ने ठंडी बोतल के लिए MRP से ₹5 ज़्यादा माँगे"),
    verdict("v2", "MRP से ज़्यादा", False, "दुकान पर MRP से ज़्यादा: नहीं",
            ["जवाब है: गलत।", "एम आर पी यानी अधिकतम खुदरा मूल्य। पैक्ड सामान इससे ज़्यादा में बेचना लीगल मेट्रोलॉजी नियमों के ख़िलाफ़ है।",
             "और कंज़्यूमर प्रोटेक्शन एक्ट में ये अनुचित व्यापार है। ठंडा करने का चार्ज भी नहीं चलेगा।",
             "कंज़्यूमर कमीशन ने कुछ रुपये ज़्यादा लेने पर भी दुकानों पर भारी जुर्माना लगाया है।"],
            [{"label": "MRP", "text": "**अधिकतम** खुदरा मूल्य, उससे ज़्यादा नहीं"},
             {"label": "क़ानून", "text": "Legal Metrology (Packaged Commodities) Rules, 2011"},
             {"label": "Consumer Protection Act, 2019", "text": "**अनुचित व्यापार** (unfair trade practice)"},
             {"label": "क्या करें", "text": "MRP ही दीजिए · शिकायत **1915**"}],
            ["अधिकतम", "लीगल मेट्रोलॉजी", "अनुचित व्यापार", "जुर्माना"]),

    # 3. TWIST: the same drink served at a restaurant table
    sc("s09", "ट्विस्ट", ["तीसरी स्थिति। उसी शाम राहुल एक रेस्टोरेंट में है।"],
       "Evening in a bright family restaurant: the restaurant waiter places a plain unbranded glass bottle of cold soft drink and a glass with ice on Rahul's table and pours it for him. Nobody speaks.",
       ["rahul", "waiter2"], False, "6.5 s", "Restaurant ambience, soft music"),
    sc("s10", "ट्विस्ट", [],
       "Rahul, sitting at the table, taps the menu card with one finger and says his line to the waiter with a confident, I-caught-you smile.",
       ["rahul", "waiter2"], True, "5 s", "Restaurant ambience", "rahul", "ये तो एम आर पी से ज़्यादा है।"),
    sc("s11", "ट्विस्ट", ["वही बोतल, मेन्यू में एम आर पी से ज़्यादा दाम। इस बार?"],
       "The waiter smiles politely with closed lips and waits; Rahul leans back with his arms crossed and a smug, tight-lipped smile, sure he has won, his mouth closed the whole time. " + QUIET,
       ["rahul", "waiter2"], True, "5 s", "Restaurant ambience"),
    ask("q3", 3, "ट्विस्ट", "रेस्टोरेंट में टेबल पर परोसी बोतल, दाम MRP से ज़्यादा"),
    verdict("v3", "ट्विस्ट", True, "टेबल पर परोसा: MRP से ज़्यादा चल सकता है",
            ["जवाब है: सही। चौंक गए?",
             "दो हज़ार सत्रह में सुप्रीम कोर्ट ने कहा कि होटल और रेस्टोरेंट सिर्फ़ बोतल नहीं बेचते, बैठने की जगह, माहौल और सर्विस भी देते हैं।",
             "इसलिए टेबल पर परोसी गई चीज़ पर एम आर पी वाला नियम वैसे लागू नहीं होता।",
             "पर काउंटर से ख़रीदी बोतल पर एम आर पी ही चलेगी। यानी दुकान पर गलत, टेबल पर सही।"],
            [{"label": "सुप्रीम कोर्ट (2017)", "text": "FHRAI v. Union of India"},
             {"label": "क्यों", "text": "रेस्टोरेंट **सर्विस** भी देता है: जगह, माहौल, परोसना"},
             {"label": "टेबल पर", "text": "MRP से ज़्यादा **चल सकता है**"},
             {"label": "काउंटर से", "text": "**MRP ही**"}],
            ["सुप्रीम कोर्ट", "सर्विस भी", "टेबल पर परोसी", "काउंटर से"]),

    # 4. Salary held after resigning
    sc("s12", "आख़िरी सैलरी", ["चौथी स्थिति। नौकरी छोड़ने के बाद राहुल का ऑफ़िस में आख़िरी दिन है।"],
       "A modern Indian office: Rahul walks up to the HR desk and places his closed laptop and a blank ID card on it; the HR executive takes them and looks at her computer screen. Nobody speaks.",
       ["rahul", "hr"], False, "6.5 s", "Office ambience, keyboards, AC hum"),
    sc("s13", "आख़िरी सैलरी", [],
       "The HR executive, seated at her desk, looks up from her screen at Rahul and says her line in a flat, routine way.",
       ["hr", "rahul"], True, "5 s", "Office ambience", "hr", "फ़ाइनल सैलरी पैंतालीस दिन बाद मिलेगी।"),
    sc("s14", "आख़िरी सैलरी", ["पैंतालीस दिन? क्या कंपनी इतने दिन सैलरी रोक सकती है?"],
       "Rahul stands frozen with his mouth closed, blinks twice and slowly folds his arms, unhappy. " + QUIET,
       ["rahul", "hr"], True, "5 s", "Office ambience"),
    ask("q4", 4, "आख़िरी सैलरी", "इस्तीफ़े के बाद HR बोली: सैलरी 45 दिन बाद"),
    verdict("v4", "आख़िरी सैलरी", False, "इस्तीफ़े के बाद सैलरी: 2 कामकाजी दिन में",
            ["जवाब है: गलत।", "कोड ऑन वेजेज़ की धारा सत्रह के तहत, जो इक्कीस नवंबर दो हज़ार पच्चीस से लागू है,",
             "इस्तीफ़ा, बर्ख़ास्तगी या छँटनी के बाद वेतन दो कामकाजी दिनों में देना होगा।",
             "ये नियम सैलरी और भत्तों पर है, बाक़ी कुछ रक़मों की अपनी समय-सीमा है।",
             "लिखित में माँगिए, और न मिले तो लेबर अथॉरिटी के पास जाइए।"],
            [{"label": "Code on Wages, 2019", "text": "धारा **17(2)**"},
             {"label": "लागू", "text": "**21 नवंबर 2025** से"},
             {"label": "नियम", "text": "वेतन **2 कामकाजी दिन** में"},
             {"label": "क्या करें", "text": "लिखित में माँगिए · **लेबर अथॉरिटी**"}],
            ["कोड ऑन वेजेज़", "इक्कीस नवंबर", "दो कामकाजी", "लिखित में"]),

    # 5. TWIST: landlord deducts for a broken geyser
    sc("s15", "सिक्योरिटी डिपॉज़िट", ["पाँचवीं स्थिति। राहुल घर ख़ाली कर रहा है।"],
       "A small rented flat with packed cardboard boxes: the landlord leads Rahul into the bathroom doorway and points at a wall-mounted geyser with a cracked cover and a loose dangling pipe. Nobody speaks.",
       ["landlord", "rahul"], False, "6.5 s", "Empty flat echo, a tap dripping"),
    sc("s16", "सिक्योरिटी डिपॉज़िट", [],
       "Back in the room, the landlord counts a small stack of rupee notes and holds them out to Rahul, saying his line calmly.",
       ["landlord", "rahul"], True, "5 s", "Empty flat echo", "landlord", "गीज़र का पैसा काटा, बाक़ी आपका।"),
    sc("s17", "सिक्योरिटी डिपॉज़िट", ["मकान मालिक ने टूटे गीज़र का पैसा डिपॉज़िट से काट लिया। ये ठीक है?"],
       "Rahul takes the notes, looks at the broken geyser over his shoulder, then back at the money, thinking. " + QUIET,
       ["rahul", "landlord"], True, "5 s", "Empty flat echo"),
    ask("q5", 5, "सिक्योरिटी डिपॉज़िट", "मकान मालिक ने टूटे गीज़र का ख़र्च डिपॉज़िट से काटा, बाक़ी लौटाया"),
    verdict("v5", "सिक्योरिटी डिपॉज़िट", True, "असली नुक़सान की कटौती: ठीक",
            ["जवाब है: सही।", "सिक्योरिटी डिपॉज़िट इसी लिए होता है: बाक़ी किराया या असली नुक़सान, जो आम टूट-फूट से ज़्यादा हो।",
             "उतना काटकर बाक़ी लौटाना ठीक है।",
             "पर बिना वजह पूरा डिपॉज़िट रख लेना, या पुराने पेंट जैसी आम टूट-फूट का पैसा काटना गलत है।",
             "तब लीगल नोटिस भेजिए, और ज़रूरत हो तो रिकवरी का केस कीजिए। नियम राज्य के हिसाब से अलग हो सकते हैं।"],
            [{"label": "डिपॉज़िट किसलिए", "text": "बाक़ी किराया या **असली नुक़सान**"},
             {"label": "ठीक", "text": "असली नुक़सान काटकर **बाक़ी लौटाना**"},
             {"label": "गलत", "text": "बिना वजह **पूरा रख लेना** · आम टूट-फूट"},
             {"label": "क्या करें", "text": "**लीगल नोटिस** · रिकवरी केस"}],
            ["इसी लिए", "बाक़ी लौटाना", "बिना वजह", "लीगल नोटिस"]),

    # 6. "No exchange" on a faulty product
    sc("s18", "नो एक्सचेंज", ["छठी और आख़िरी स्थिति। राहुल का नया मिक्सर पहले ही दिन ख़राब निकला।"],
       "An Indian electronics shop counter: Rahul places a brand-new white mixer-grinder in its open box on the counter and presses its switch to show it does not work; the electronics shopkeeper watches, unimpressed. Nobody speaks.",
       ["rahul", "dealer"], False, "6.5 s", "Shop ambience, street noise outside"),
    sc("s19", "नो एक्सचेंज", [],
       "The electronics shopkeeper taps a blank board on the wall behind him with his finger and says his line firmly.",
       ["dealer", "rahul"], True, "5 s", "Shop ambience", "dealer", "बिल पर लिखा है, नो एक्सचेंज।"),
    sc("s20", "नो एक्सचेंज", ["ख़राब सामान, और जवाब: नो एक्सचेंज। क्या दुकानदार ऐसा कह सकता है?"],
       "Rahul looks from the shopkeeper to the dead mixer and back, stunned, holding the bill in his hand. " + QUIET,
       ["rahul", "dealer"], True, "5 s", "Shop ambience"),
    ask("q6", 6, "नो एक्सचेंज", "ख़राब मिक्सर, दुकानदार बोला: बिल पर लिखा है नो एक्सचेंज"),
    verdict("v6", "नो एक्सचेंज", False, "ख़राब सामान पर 'नो एक्सचेंज': नहीं चलेगा",
            ["जवाब है: गलत।", "कंज़्यूमर कमीशन ने कहा है कि बिल पर छपी ऐसी एकतरफ़ा शर्तें अनुचित व्यापार हैं।",
             "ख़राब सामान पर आपका हक़ है: मरम्मत, बदलना या पैसे वापस।",
             "हाँ, सही चल रहा सामान सिर्फ़ मन बदलने पर लौटाना दुकानदार की मर्ज़ी है।",
             "न मानें तो ज़िले के कंज़्यूमर कमीशन में जाइए, या ई दाख़िल वेबसाइट पर ऑनलाइन शिकायत कीजिए।"],
            [{"label": "Consumer Protection Act, 2019", "text": "एकतरफ़ा शर्त = **अनुचित व्यापार**"},
             {"label": "ख़राब सामान", "text": "**मरम्मत · बदलना · पैसे वापस**"},
             {"label": "सही सामान", "text": "मन बदला तो **दुकानदार की मर्ज़ी**"},
             {"label": "क्या करें", "text": "ज़िला कंज़्यूमर कमीशन · **e-Daakhil**"}],
            ["एकतरफ़ा", "मरम्मत", "मन बदलने", "ई दाख़िल"]),

    # Ending
    sc("s21", "आपका स्कोर", ["राहुल का हफ़्ता मुश्किल था, पर अब उसे अपने हक़ पता हैं।"],
       "Night in Rahul's small flat: Rahul sits relaxed on his bed, neatly stacks the old bills into a pile, and smiles to himself with quiet confidence. " + QUIET,
       ["rahul"], False, "6.5 s", "Quiet night room tone, crickets"),
    card("c02", "आपका स्कोर", ["छह में से आपके कितने सही हुए? कमेंट में अपना स्कोर लिखिए।",
                               "और भाग दो के लिए, आपके साथ हुई कोई ऐसी स्थिति कमेंट में बताइए।",
                               "ये वीडियो सिर्फ़ जानकारी के लिए है, क़ानूनी सलाह नहीं।"],
         {"style": "exam", "heading": "आपका स्कोर?", "items": [
             {"label": "1", "text": "सर्विस चार्ज: **गलत**"}, {"label": "2", "text": "दुकान पर MRP से ज़्यादा: **गलत**"},
             {"label": "3", "text": "टेबल पर MRP से ज़्यादा: **सही**"}, {"label": "4", "text": "सैलरी 45 दिन बाद: **गलत**"},
             {"label": "5", "text": "गीज़र की कटौती: **सही**"}, {"label": "6", "text": "ख़राब सामान पर नो एक्सचेंज: **गलत**"}]}),
    {"type": "professor", "id": "p_outro", "chapter": "आपका स्कोर", "line": "याद रखिए, क़ानून जानना ही आपकी ताक़त है।", "narration": []},
]

story = {
    "slug": SLUG, "language": "hindi", "continuous": True, "voice_engine": "chatterbox_mtl", "voice_checked": ["कंज़्यूमर कमीशन ने कहा है कि बिल पर छपी ऐसी एकतरफ़ा शर्तें अनुचित व्यापार हैं।", "न मानें तो ज़िले के कंज़्यूमर कमीशन में जाइए, या ई दाख़िल वेबसाइट पर ऑनलाइन शिकायत कीजिए।", "रुकिए। सोचिए, और कमेंट में लिखिए: सही या गलत।", "तीन, दो, एक।", "और कंज़्यूमर प्रोटेक्शन एक्ट में ये अनुचित व्यापार है। ठंडा करने का चार्ज भी नहीं चलेगा।", "वही बोतल, मेन्यू में एम आर पी से ज़्यादा दाम। इस बार?", "इसलिए टेबल पर परोसी गई चीज़ पर एम आर पी वाला नियम वैसे लागू नहीं होता।", "कोड ऑन वेजेज़ की धारा सत्रह के तहत, जो इक्कीस नवंबर दो हज़ार पच्चीस से लागू है,", "सिक्योरिटी डिपॉज़िट इसी लिए होता है: बाक़ी किराया या असली नुक़सान, जो आम टूट-फूट से ज़्यादा हो।"],  # heard right by Whisper large-v3, 10 Dec
    "case": "कानूनन सही या गलत? भाग 1", "citation": "Consumer & everyday law", "year": 2026,
    "court": "Consumer Protection Act 2019 · Legal Metrology · Code on Wages", "bench": "",
    "subject": "Everyday Law", "topic": "Six everyday situations: service charge, MRP, final salary, security deposit, no-exchange",
    "principle": "Know your everyday rights: service charge is voluntary, MRP is the ceiling over the counter, wages within two working days of leaving, deposits refunded less genuine dues, defective goods can be returned.",
    "look": LOOK, "cast": CAST, "beats": B,
    "thumbnail": {"scene": "s05", "text": "सही या गलत?"},
    "shorts": [{"title": "सर्विस चार्ज देना ज़रूरी?", "start": "s03", "end": "v1"}],
    "title": "कानूनन सही या गलत? भाग 1 | Service Charge, MRP, Salary, Deposit, No Exchange | अपने हक़ जानिए",
    "summary": "रेस्टोरेंट का सर्विस चार्ज, MRP से ज़्यादा दाम, इस्तीफ़े के बाद सैलरी, सिक्योरिटी डिपॉज़िट और 'नो एक्सचेंज': रोज़ की 6 स्थितियाँ — आप बताइए, सही या गलत?",
    "tags": ["कानूनन सही या गलत", "consumer rights India", "service charge", "MRP", "final settlement 2 days", "security deposit", "no exchange policy", "The LLB Guide", "हिंदी"],
    "pinned_comment": "6 में से आपके कितने सही हुए? अपना स्कोर लिखिए 👇",
    "check": ["CCPA guidelines 4 July 2022; Delhi HC (Prathiba M. Singh J) 28 March 2025 upheld; appeals admitted, no interim relief",
              "MRP: Legal Metrology (Packaged Commodities) Rules 2011; CPA 2019 s.2(47) unfair trade practice",
              "FHRAI v. Union of India (SC, Dec 2017): Legal Metrology MRP rule not applicable to food/drink served in hotels and restaurants",
              "Code on Wages 2019 s.17(2), in force 21 Nov 2025: wages within two working days of resignation/removal/retrenchment",
              "Security deposit: contract + state rent law; deductions only for genuine dues/damage beyond normal wear",
              "'Goods once sold will not be taken back' held unfair trade practice by consumer commissions (e.g. Ernakulam DCDRC 2024); defective goods"],
    "approved": False,
}
# Hand fixes after looking at the takes (10 Dec): gibberish boards blurred, a passer-by trimmed off
FIX = {"s06": {"cut": [2.4, None]},
       "s03": {"blur": [[904, 88, 56, 84]]}, "s05": {"blur": [[904, 88, 56, 84]]},
       "s04": {"blur": [[700, 56, 260, 112], [832, 168, 128, 140], [402, 326, 96, 36]]},
       **{k: {"blur": [[78, 166, 132, 74], [588, 170, 114, 66]]} for k in ("s09", "s10", "s11")},
       **{k: {"blur": [[22, 146, 122, 80], [480, 172, 210, 64]]} for k in ("s18", "s19", "s20")}}
for b in B:
    b.update(FIX.get(b["id"], {}))
os.makedirs(os.path.dirname(OUT), exist_ok=True)
json.dump(story, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(OUT, len(B), "beats,", sum(1 for b in B if b["type"] == "scene"), "scenes,",
      sum(len(b.get("narration", [])) for b in B), "narration lines")
