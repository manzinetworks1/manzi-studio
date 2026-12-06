"""Master-Prompt Masala Shorts, followed step by step (6 Dec 2026). Story: Idea 4 (AI voice scam), 1 minute.
Writes the step-by-step output (steps 1-5) as markdown and one engine job that makes every character image,
every scene image and every scene video with MiniMax H3, exactly from the prompts below.
python lab/masala_doc/nakli_awaaz.py"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))

IDEAS = [
    ("1 - Night-shift", "रात 3 बजे पेट्रोल पंप पर आई वो लड़की 😱 | Night Shift Ka Raaz | Hindi Thriller Story",
     "पेट्रोल पंप पर रात की शिफ्ट करने वाला लड़का हर रात 3 बजे आने वाली एक लड़की की मदद करता है, और आख़िर में पता चलता है कि वो पंप लूटने आए गिरोह से उसे बचाने आती थी।",
     "A fuel nozzle dripping in slow motion under a flickering tube-light, one drop for every second left before 3 AM."),
    ("2 - Action / bullying", "कॉलेज के गुंडे ने चायवाले को थप्पड़ मारा… फिर जो हुआ 🔥 | Bully Ko Sabak",
     "कॉलेज के बाहर चायवाले को रोज़ परेशान करने वाला अमीर गुंडा उस दिन चुप हो जाता है जब पता चलता है कि चायवाला ही कॉलेज का नया प्रिंसिपल बनकर आया है।",
     "A glass of chai shattering on the road, the tea spreading like a map of everything about to change."),
    ("3 - False identity romance", "Instagram वाला 'Army Officer' निकला फ़्रॉड 💔 | Online Pyaar Ka Sach",
     "एक लड़की Instagram पर मिले 'आर्मी ऑफ़िसर' से प्यार कर बैठती है, पर पहली मुलाक़ात में उसका छोटा भाई ही उस नकली प्रोफ़ाइल को पकड़ लेता है।",
     "A phone screen glowing with a uniformed profile photo, slowly cracking like a mirror."),
    ("9 - AI extortion", "बेटे की आवाज़ में आया फ़ोन… माँ भेजने वाली थी 50,000 😱 | AI Voice Scam | Saas Bahu Drama",
     "AI से बनी बेटे की नकली आवाज़ सुनकर घबराई सास पैसे भेजने ही वाली होती है, तभी जिस बहू को वो रोज़ ताने देती थी वही एक सवाल से ठग को पकड़ लेती है और सास उसे बेटी मान लेती है।",
     "An old landline-style ring tone shaped as a sound wave that slowly morphs into a fake human face."),
    ("6 - Animals helping humans", "गाय ने बचाई किसान की जान 🙏 | Gaumata Ka Chamatkar | Emotional Village Story",
     "क़र्ज़ में डूबा किसान अपनी बूढ़ी गाय बेचने जाता है, पर रास्ते में वही गाय उसे साँप से बचा लेती है और गाँव वाले मिलकर उसका क़र्ज़ चुका देते हैं।",
     "A cow's bell ringing alone in a misty field, the sound pulling the camera towards a man in danger."),
    ("14 - Love in old age", "70 साल की उम्र में पहला Valentine 💌 | Budhape Ka Pyaar | Heart Touching",
     "पार्क में रोज़ मिलने वाले दो विधुर-विधवा बुज़ुर्गों की दोस्ती पर बच्चे हँसते हैं, पर पोती दोनों की शादी करवाकर सबको चुप कर देती है।",
     "Two walking sticks resting side by side on a park bench, their shadows slowly touching at sunset."),
    ("12 - Magical instance", "पुराने बक्से में मिली दादी की चिट्ठी ✉️ और बदल गई किस्मत | Jaadui Chitthi",
     "बेरोज़गार लड़के को दादी के बक्से में एक चिट्ठी मिलती है जिसमें लिखे हर काम से उसकी ज़िंदगी बदलती जाती है, और आख़िरी लाइन में दादी का राज़ खुलता है।",
     "Dust lifting off an old tin trunk in a ray of sunlight, forming letters in the air."),
    ("11 - Village girl revenge", "गाँव की बेटी ने सरपंच को सिखाया सबक 🔥 | Gaon Ki Sherni",
     "सरपंच के बेटे ने जिस लड़की का मज़ाक उड़ाया था, वही लड़की IAS बनकर गाँव लौटती है और उसी पंचायत में सरपंच के घोटाले खोल देती है।",
     "A muddy footprint in the village lane slowly turning into the shiny shoe of an officer stepping out of a car."),
    ("7 - Street confrontation", "बाइक वाले ने बुज़ुर्ग को धक्का दिया… पूरी सड़क ने देखा 😡 | Road Rage Story",
     "सड़क पर बुज़ुर्ग रिक्शावाले को धक्का देने वाला बाइकर तब शर्म से झुक जाता है जब रिक्शावाला उसके बचपन का वही मास्टर निकलता है जिसने उसे पढ़ाया था।",
     "A spinning bicycle-rickshaw wheel slowing down until it stops on a single torn schoolbook page."),
    ("13 - Couple romance", "पति ने भूल गया Anniversary… पर पत्नी का सरप्राइज़ देखकर रो पड़ा 😭 | Pati Patni Ka Pyaar",
     "शादी की सालगिरह भूल जाने पर नाराज़ पत्नी पूरे दिन चुप रहती है, पर रात को पता चलता है कि उसने पति के लिए उसका सबसे बड़ा सपना पूरा कर दिया है।",
     "A wall calendar page fluttering to the floor, one date circled in red lipstick."),
]
PICK = 3  # Idea 4

TITLE = IDEAS[PICK][1]
SCRIPT = [  # (speaker, line) — 1 minute, ~145 spoken words
    ("सावित्री", "रोहन? बेटा, क्या हुआ? तू रो क्यों रहा है?"),
    ("रोहन (फ़ोन की आवाज़)", "माँ, मेरा एक्सीडेंट हो गया है, पुलिस पकड़ के ले गई है। अभी पचास हज़ार भेजो, और किसी को मत बताना, नेहा को भी नहीं!"),
    ("सावित्री", "हाँ बेटा, अभी भेजती हूँ, तू घबरा मत।"),
    ("नेहा", "मम्मी जी, किसका फ़ोन है? आप काँप क्यों रही हो?"),
    ("सावित्री", "तू बीच में मत पड़! मेरा बेटा मुसीबत में है, और तुझे बस सवाल सूझते हैं।"),
    ("नेहा", "रोहन, एक बात बताओ। शादी की रात तुमने मुझे कौनसी मिठाई खिलाई थी?"),
    ("रोहन (फ़ोन की आवाज़)", "अरे, वो, लड्डू! जल्दी पैसे भेजो!"),
    ("नेहा", "मम्मी जी, रोहन ने उस रात गुलाब जामुन खिलाए थे। ये रोहन नहीं, AI से बनाई नकली आवाज़ है।"),
    ("सावित्री", "हे भगवान! मैं तो अपनी पूरी जमा-पूँजी दे देती।"),
    ("रोहन (वीडियो कॉल)", "माँ, मैं ऑफ़िस में हूँ, बिल्कुल ठीक हूँ!"),
    ("सावित्री", "आज तक तुझे बहू समझा, आज से तू मेरी बेटी है।"),
    ("नेहा", "बस मम्मी जी, अनजान कॉल पर कभी पैसे मत भेजना, पहले घर में पूछना।"),
]

BIBLE = ("Photorealistic Indian human characters like real actors from a realistic Indian television serial, realistic Indian facial "
         "anatomy, natural Indian skin texture, realistic expressive eyes, natural realistic hair, believable age and body proportions, "
         "natural human posture, emotionally expressive face, cinematic live-action appearance, realistic Indian family-drama aesthetic. "
         "Never cartoon, anime, 3D cartoon or plastic AI look.")
CHARS = [
    ("savitri", "Savitri", 58, "Mother-in-law (saas), widow, strict but loving",
     "58-year-old Indian woman, round face with soft wrinkles near the eyes, wheatish-brown skin, black-and-grey hair in a tight low bun, "
     "small red bindi, gold nose pin, slightly heavy build; wears a cream cotton saree with a thin maroon border, gold bangles and a gold chain; "
     "expressions range from stern and sharp-tongued to panic and tearful gratitude"),
    ("neha", "Neha", 28, "Daughter-in-law (bahu), calm, smart, quietly strong",
     "28-year-old Indian woman, oval face, fair-wheatish skin, large dark expressive eyes, long black hair in a loose side braid, sindoor in "
     "her hair parting, mangalsutra, small gold earrings; wears a sky-blue cotton salwar kameez with a white dupatta; expressions range "
     "from patient and hurt to sharp, confident and caring"),
    ("rohan", "Rohan", 31, "Savitri's son, Neha's husband, works in an office",
     "31-year-old Indian man, clean-shaven, short neat black hair, dusky-wheatish skin, friendly face; wears a white formal shirt with a "
     "navy tie and an office ID card; expressions cheerful and relaxed"),
]
HOME = ("a middle-class Indian living room in the afternoon: beige walls, a wooden sofa with floral cushions, a small temple shelf with a "
        "brass diya, family photos on the wall, warm window light")
SAV = "Savitri (58, Indian woman, soft wrinkles, grey-black hair in a low bun, red bindi, gold nose pin, cream saree with a maroon border, gold bangles)"
NEHA = "Neha (28, Indian woman, long black side braid, sindoor, mangalsutra, sky-blue salwar kameez with a white dupatta)"
ROHAN = "Rohan (31, Indian man, clean-shaven, short black hair, white shirt, navy tie, office ID card)"
CAM = "9:16 vertical, photorealistic cinematic Indian TV-serial look"
SCENES = [  # (description, image prompt, video prompt action, dialogue, duration)
    ("Hook: Savitri gets a panicked call", f"Medium close-up of {SAV} standing in {HOME}, holding a smartphone to her ear, eyes wide with sudden fear. {CAM}.",
     "Slow push-in from medium to close-up on Savitri's face as panic grows; she grips the phone tighter, her other hand on her chest. Soft afternoon window light, shallow depth of field.",
     "सावित्री: रोहन? बेटा, क्या हुआ? तू रो क्यों रहा है?", "5 s"),
    ("The fake son's voice on speaker", f"Close-up of {SAV} holding a smartphone on loudspeaker near her face in {HOME}, the call screen glowing, tears forming in her eyes. {CAM}.",
     "Static close shot; Savitri listens in shock to the voice coming from the phone, lips trembling, a tear rolls down. The phone screen glows on her face.",
     "फ़ोन से रोहन की आवाज़: माँ, मेरा एक्सीडेंट हो गया है, पुलिस पकड़ के ले गई है। अभी पचास हज़ार भेजो, और किसी को मत बताना, नेहा को भी नहीं!", "8 s"),
    ("Savitri opens the payment app", f"Over-the-shoulder shot of {SAV} in {HOME}, nervously tapping a UPI payment app on her smartphone, her hands shaking. {CAM}.",
     "Slow tilt from Savitri's frightened face down to her shaking thumb over the phone screen as she starts typing an amount.",
     "सावित्री: हाँ बेटा, अभी भेजती हूँ, तू घबरा मत।", "4.5 s"),
    ("Neha walks in", f"Medium shot of {NEHA} entering {HOME} from the kitchen doorway, wiping her hands on her dupatta, looking with concern towards Savitri on the sofa. {CAM}.",
     "Camera follows Neha as she walks in and stops, worried, looking at Savitri; she speaks gently.",
     "नेहा: मम्मी जी, किसका फ़ोन है? आप काँप क्यों रही हो?", "5 s"),
    ("Savitri snaps at Neha", f"Medium two-shot in {HOME}: {SAV} sitting on the sofa clutching her phone, angrily turning to {NEHA} standing beside her. {CAM}.",
     "Quick push-in on Savitri as she snaps at Neha with anger and fear; Neha flinches, hurt.",
     "सावित्री: तू बीच में मत पड़! मेरा बेटा मुसीबत में है, और तुझे बस सवाल सूझते हैं।", "6.5 s"),
    ("Neha takes the phone and tests the caller", f"Close-up of {NEHA} in {HOME}, holding Savitri's smartphone on loudspeaker in front of her, eyes narrowed, calm and sharp. {CAM}.",
     "Slow dolly-in on Neha's determined face as she speaks clearly into the phone; Savitri's worried face is softly blurred behind her.",
     "नेहा: रोहन, एक बात बताओ। शादी की रात तुमने मुझे कौनसी मिठाई खिलाई थी?", "6.5 s"),
    ("The fake voice slips", f"Extreme close-up of a smartphone on loudspeaker in {NEHA}'s hand, the call screen showing an unknown number, Neha's suspicious eyes in the background. {CAM}.",
     "Rack focus from the phone screen to Neha's eyes as she hears the answer and realises the truth; one eyebrow rises.",
     "फ़ोन से आवाज़: अरे, वो, लड्डू! जल्दी पैसे भेजो!", "4.5 s"),
    ("Neha exposes the AI voice", f"Medium two-shot in {HOME}: {NEHA} cutting the call and turning to {SAV}, holding up the phone, confident; Savitri stunned. {CAM}.",
     "Camera arcs slowly around the two women as Neha ends the call and explains firmly; Savitri's expression changes from confusion to shock.",
     "नेहा: मम्मी जी, रोहन ने उस रात गुलाब जामुन खिलाए थे। ये रोहन नहीं, AI से बनाई नकली आवाज़ है।", "8 s"),
    ("Savitri realises", f"Close-up of {SAV} in {HOME}, hand over her mouth, eyes filled with tears of shock and relief. {CAM}.",
     "Slow push-in on Savitri's face as she sinks onto the sofa, trembling, tears falling.",
     "सावित्री: हे भगवान! मैं तो अपनी पूरी जमा-पूँजी दे देती।", "5 s"),
    ("The real Rohan on video call", f"Close-up of a smartphone screen showing a video call with {ROHAN} smiling at his office desk, held by Savitri's hand with gold bangles in {HOME}. {CAM}.",
     "Static shot on the phone screen; Rohan waves and smiles reassuringly in the video call.",
     "रोहन (वीडियो कॉल): माँ, मैं ऑफ़िस में हूँ, बिल्कुल ठीक हूँ!", "4.5 s"),
    ("Savitri accepts Neha as her daughter", f"Medium two-shot in {HOME}: {SAV} hugging {NEHA} tightly, both emotional, warm window light behind them. {CAM}.",
     "Slow circular camera move around the hugging women; Savitri holds Neha's face lovingly and speaks with tears.",
     "सावित्री: आज तक तुझे बहू समझा, आज से तू मेरी बेटी है।", "5 s"),
    ("Neha's message", f"Medium close-up of {NEHA} in {HOME}, holding Savitri's hands, smiling gently with moist eyes. {CAM}.",
     "Gentle push-in on Neha as she speaks softly but firmly to Savitri; warm golden light.",
     "नेहा: बस मम्मी जी, अनजान कॉल पर कभी पैसे मत भेजना, पहले घर में पूछना।", "6.5 s"),
]


def write_doc():
    L = [f"# Master Prompt — Masala Shorts, followed step by step\n", "## STEP 1: Story Ideas\n"]
    for i, (cat, t, one, hook) in enumerate(IDEAS, 1):
        L += [f"Idea {i}:", f"Title: {t}", f"One-sentence story: {one}", f"Opening Hook Metaphor: {hook}", ""]
    L += [f"**Picked: Idea {PICK + 1}** (category {IDEAS[PICK][0]})\n", "## STEP 2: Duration\n1 minute\n", "## STEP 3: Complete Script\n",
          f"**{TITLE}**\n"]
    L += [f"**{s}:** {t}" for s, t in SCRIPT]
    words = sum(len(t.split()) for _, t in SCRIPT)
    L += [f"\n_({words} spoken words)_\n", "Script complete. Type 'next' for Character Design & Image-Generation Prompts.\n",
          "## STEP 4: Character Design & Image-Generation Prompts\n"]
    for cid, n, age, role, desc in CHARS:
        L += [f"**{n}, {age}, {role}**", f"Description: {desc}.",
              f"IMAGE PROMPT (16:9): {char_prompt(desc)}", ""]
    L += ["Characters ready. Type 'next' for Story Structure + Scene Image & Video Prompts.\n", "## STEP 5: Story Structure + Scenes\n",
          "ACT 1: Savitri gets a crying call in her son's voice asking for ₹50,000 secretly; she starts paying.",
          "ACT 2: Neha, whom she always taunts, asks what's wrong and gets scolded; Neha tests the caller with a question only Rohan knows.",
          "ACT 3: The voice answers wrong — it was an AI fake; the real Rohan is safe at office; Savitri accepts Neha as her daughter.\n"]
    for i, (d, img, act, dlg, dur) in enumerate(SCENES, 1):
        L += [f"**Scene {i}: {d}**", f"IMAGE PROMPT: {img} {BIBLE}", f"VIDEO PROMPT ({dur}, 9:16): {act} {CAM}. Dialogue (Hindi): {dlg}", ""]
    L += ["All prompts ready."]
    open(os.path.join(HERE, "nakli_awaaz.md"), "w", encoding="utf-8").write("\n".join(L))
    return words


def char_prompt(desc):
    return f"Character reference portrait, 16:9 frame, waist-up, plain softly lit Indian home background: a {desc}. {BIBLE}"


def write_job():
    S, seed = [], 7100000
    for cid, n, age, role, desc in CHARS:
        seed += 1
        S.append({"id": f"char-{cid}", "kind": "scene", "seed": seed, "scene": char_prompt(desc) + " Nobody speaks.", "dialogue": "",
                  "language": "Hindi", "sound": "silence", "aspect": "16:9 Landscape", "duration": "3 s", "preview": "544p",
                  "preview_fallback": ["480p", "384p"], "save_frame": True, "frame_time": "end"})
    for i, (d, img, act, dlg, dur) in enumerate(SCENES, 1):
        seed += 10
        S.append({"id": f"img{i:02d}", "kind": "scene", "seed": seed, "scene": f"{img} {BIBLE} Still moment, nobody speaks.", "dialogue": "",
                  "language": "Hindi", "sound": "silence", "aspect": "9:16 Portrait", "duration": "3 s", "preview": "544p",
                  "preview_fallback": ["480p", "384p"], "save_frame": True, "frame_time": 1.5})
        line = dlg.split(":", 1)[1].strip()
        S.append({"id": f"vid{i:02d}", "kind": "scene", "seed": seed + 1, "scene": f"{act} {CAM}. Dialogue (Hindi): {dlg}",
                  "dialogue": line, "language": "Hindi", "sound": "", "aspect": "9:16 Portrait", "duration": dur, "preview": "544p",
                  "preview_fallback": ["480p", "384p"], "start_image": f"img{i:02d}"})
    job = {"run_id": "nakli-awaaz", "purpose": "Master-Prompt Masala Short (Idea 4, AI voice scam), followed exactly: characters, scene images, scene videos",
           "inputs": [], "frames": {}, "scene_time_limit_min": 150, "scenes": S}
    json.dump(job, open(os.path.join(REPO, "engine", "jobs", "nakli-awaaz.json"), "w"), ensure_ascii=False, indent=2)
    return len(S)


if __name__ == "__main__":
    print(write_doc(), "words;", write_job(), "clips")
