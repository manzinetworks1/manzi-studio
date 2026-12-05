"""मम्मी vs GPS: one Kaggle job for the whole film.
Stills (car exterior, family two-shot, Pinky close-up) -> one continuous chain inside the car (one on-screen speaker per
segment, reaction segments for the GPS lines) -> Pinky cut-ins -> wedding arrival -> GPS voice clips (sound only).
Usage: python lab/gps_job.py  (writes engine/jobs/gps-film.json and lab/gps/plan.json for the edit)"""
import json, os

LOOK = ("Film look: photorealistic live-action Indian family comedy film, shot on a cinema camera, warm evening light, natural skin "
        "texture, subtle film grain. Upright, widescreen 16:9 film frame. Nobody looks into the camera lens. No text, no captions, "
        "no logos, no readable letters anywhere; shop signs and number plates are blank.")
PAPA = ("Papa (Ramesh, 52, Indian man: round face, neat grey moustache, receding grey hair, thin metal glasses, wheatish skin, "
        "slightly plump, light-blue formal shirt)")
MUMMY = ("Mummy (Sunita, 48, Indian woman: oval face, red bindi, sindoor in her hair parting, hair in a neat bun, bright maroon silk "
         "saree with a gold border, gold earrings)")
PINKY = ("Pinky (20, Indian young woman: long straight black hair, small nose stud, pink kurti, holding up her smartphone to film)")
CAR = ("inside a small silver hatchback car driving through an Indian city in the evening, filmed from the front through the windscreen: "
       f"{PAPA} at the steering wheel on the left of the frame, {MUMMY} in the front passenger seat on the right of the frame, "
       f"{PINKY} in the back seat between them. A smartphone showing a navigation map is mounted on the dashboard. City lights "
       "and traffic pass by outside the windows")
CAR_SOUND = "Car engine hum, city traffic outside, indicator ticking now and then, no voices, no music"


def secs(words):  # rule 37: about 2.5 Hindi words per second + 1 s, on H3's duration steps
    need = words / 2.5 + 1.2
    return next(f"{d} s" for d in (3, 4.5, 5, 6.5, 8, 10) if d >= need)


chain = [  # (id, kind, who, line, action). kind: say (on-screen line) / gps (reaction under a GPS voice line) / beat
    ("c01", "gps", None, "दो सौ मीटर बाद दाएं मुड़ें।", "Papa glances at the phone on the dashboard and nods; Mummy leans towards the phone and frowns"),
    ("c02", "say", "Mummy", "दाएं नहीं, बाएं। शर्मा जी के घर से जाते हैं।", "Mummy turns to Papa and points left with her whole hand"),
    ("c03", "gps", None, "रीरूटिंग।", "Papa sighs and turns the steering wheel to the left; the city lights swing across the windows; Mummy nods, satisfied"),
    ("c04", "gps", None, "सीधे चलते रहें।", "Papa drives straight on; Mummy narrows her eyes at the phone"),
    ("c05", "say", "Mummy", "यहाँ से मत जाओ, यहाँ गड्ढे हैं।", "Mummy waves her hand at the road ahead and turns to Papa"),
    ("c06", "gps", None, "मैडम, गड्ढे मैंने नहीं बनाए।", "Papa bursts out laughing, shoulders shaking, laughter only and no words; Mummy glares at the phone, offended"),
    ("c07", "say", "Mummy", "ये फ़ोन मुझसे बहस कर रहा है।", "Mummy points at the phone on the dashboard, outraged, looking at Papa"),
    ("c08", "gps", None, "मैं सैटेलाइट से देख रही हूँ।", "Papa presses his lips together to stop laughing; Mummy's jaw drops, staring at the phone"),
    ("c09", "say", "Mummy", "मैं पच्चीस साल से इसी शहर में हूँ!", "Mummy leans towards the phone, furious, tapping her chest"),
    ("c10", "gps", None, "सर, आप सही जा रहे थे।", "Papa sits up straight, a proud smile spreading on his face; Mummy turns slowly to look at him"),
    ("c11", "say", "Papa", "सुना ना!", "Papa raises his eyebrows at Mummy, smug, both hands on the wheel"),
    ("c12", "say", "Mummy", "ये तो आपकी सगी बहन लग रही है!", "Mummy folds her arms and turns to Papa, sarcastic"),
    ("c13", "gps", None, "सर, कल आप समोसे के लिए रुके थे। डॉक्टर ने मना किया था ना।",
     "Papa's smile freezes, his eyes go wide behind his glasses; Mummy turns very, very slowly towards him"),
    ("c14", "beat", None, "", "Silence: Mummy stares at Papa with narrowed eyes; Papa stares straight ahead at the road, sweating, gulping"),
    ("c15", "gps", None, "मैं थक गई हूँ। मेरी भी कोई इज़्ज़त है।", "Papa and Mummy both turn and stare at the phone, stunned, mouths open"),
    ("c16", "gps", None, "रीरूटिंग। अब से मम्मी के हिसाब से।", "Mummy straightens up with a proud victorious smile; Papa lets out a long tired sigh"),
    ("c17", "say", "Mummy", "अब आई अकल।", "Mummy adjusts her saree on her shoulder, proud, looking at the phone"),
]
pinky = [  # cut-ins: (after chain id, id, line)
    ("c09", "p1", "मम्मी, ये वायरल होगा।"),
    ("c14", "p2", "पापा, गए आप।"),
    ("c15", "p3", "पापा, GPS रो रहा है!"),
]
gps_extra = [("g99", "मैडम, अगली बार आप ही चला लेना।")]  # after the credits


def scene(id, prompt, line, sound, dur, seed, size="544p", **kw):
    d = {"id": id, "kind": "scene", "seed": seed, "scene": prompt, "dialogue": line, "language": "Hindi", "sound": sound,
         "aspect": "16:9 Landscape", "duration": dur, "preview": size, "preview_fallback": ["480p", "384p"]}
    d.update(kw)
    return d


S, checks, seed = [], [], 6100000
S.append(scene("st-ext", f"Wide shot of a small silver hatchback car driving through a busy Indian city street in the evening, "
               f"street lights and shop lights glowing, traffic around it; the camera follows the car. {LOOK}", "",
               "City traffic, horns far away, light upbeat comedic music", "5 s", seed))
S.append(scene("st-car", f"Static shot {CAR}. Papa drives calmly; Mummy sits upright looking ahead; Pinky in the back looks at her phone. "
               f"All three faces clearly visible and well lit. Nobody speaks. {LOOK}", "", CAR_SOUND, "3 s", seed + 1,
               save_frame=True, frame_time="end"))
S.append(scene("st-pinky", f"Medium close-up in the back seat of a small car in the evening, filmed from the front seat: {PINKY}, "
               f"grinning, filming the front seats with her phone, city lights passing outside the window behind her. Nobody speaks. {LOOK}",
               "", CAR_SOUND, "3 s", seed + 2, save_frame=True, frame_time="end"))
prev = None
for i, (cid, kind, who, line, action) in enumerate(chain):
    seed += 10
    head = ("One continuous shot, continuing exactly from the previous moment, " if prev else "One continuous shot, ") + CAR + ". "
    if kind == "say":
        other = "Mummy" if who == "Papa" else "Papa"
        body = (f"{action}. {who} says the whole line quickly in one breath right at the start of the shot, with clear mouth movements, "
                f"face in three-quarter view towards {other}; {other} listens and does not speak; Pinky stays silent. ")
        snd = f"Car engine hum, city traffic, {who}'s {'male' if who == 'Papa' else 'female'} Hindi voice, no music"
        sc = scene(cid, head + body + LOOK, line, snd, secs(len(line.split())), seed)
        checks.append({"id": cid, "line": line, "lang": "hi", "takes": "auto"})
    else:
        body = f"{action}. Nobody in the car speaks. "
        dur = secs(len(line.split())) if kind == "gps" else "3 s"
        sc = scene(cid, head + body + LOOK, "", CAR_SOUND, dur, seed)
    if prev:
        sc.update(continue_clip=prev, overlap=18)
    else:
        sc["start_image"] = "st-car"
    S.append(sc)
    prev = cid
for after, pid, line in pinky:
    seed += 10
    S.append(scene(pid, f"Medium close-up in the back seat of a small car in the evening, filmed from the front seat: {PINKY}, "
                   f"filming her parents with her phone; she says the whole line quickly in one breath right at the start, with clear "
                   f"mouth movements, grinning, looking at the front seats, not into the camera. {LOOK}", line,
                   "Car engine hum, city traffic, a young woman's Hindi voice, no music", secs(len(line.split())), seed,
                   start_image="st-pinky"))
    checks.append({"id": pid, "line": line, "lang": "hi", "takes": "auto"})
seed += 10
S.append(scene("w1", f"Wide shot at night: a small silver hatchback car pulls up and stops in front of a brightly lit Indian wedding hall "
               f"decorated with marigold garlands and strings of fairy lights; a brass band plays at the gate, guests in festive clothes. {LOOK}",
               "", "Indian wedding brass band music, happy crowd, car stopping", "5 s", seed))
for wid, who, line, action in (("w2", "Papa", "ये मेहरा जी की शादी नहीं है।", "The car has stopped; wedding lights and marigold garlands glow outside. Papa looks out of his window, confused, then turns to Mummy"),
                                ("w3", "Mummy", "खाना अच्छा लग रहा है। बैठ जाओ।", "Mummy is already opening her door with a happy smile, sniffing the air")):
    seed += 10
    other = "Mummy" if who == "Papa" else "Papa"
    S.append(scene(wid, f"One continuous shot, continuing exactly from the previous moment, {CAR}. {action}. {who} says the whole line quickly "
                   f"in one breath right at the start, with clear mouth movements, face in three-quarter view towards {other}. {LOOK}", line,
                   f"Wedding band music outside, happy crowd, {who}'s Hindi voice", secs(len(line.split())), seed,
                   continue_clip=prev if wid == "w2" else "w2", overlap=18))
    checks.append({"id": wid, "line": line, "lang": "hi", "takes": "auto"})
gps_lines = [(c[0], c[3]) for c in chain if c[1] == "gps"] + gps_extra
for gid, line in gps_lines:
    seed += 10
    sob = "crying" in line or "थक गई" in line
    S.append(scene(f"v-{gid}", "Medium close-up of an Indian woman voice-over artist in a quiet recording studio, speaking into a microphone "
                   + ("in a trembling, sobbing, emotional voice, " if sob else "in a calm, polite, very clear navigation-assistant voice, ")
                   + "speaking Hindi clearly at a natural pace, finishing the whole line by the third second. Only this one person. Photorealistic.",
                   line, "A quiet room, only the spoken voice, no music, no other sounds", "5 s", seed, size="384p", takes=3))
    checks.append({"id": f"v-{gid}", "line": line, "lang": "hi", "takes": "auto"})

job = {"run_id": "gps-film", "purpose": "मम्मी vs GPS: all scenes (stills, continuous car chain, Pinky cut-ins, wedding, GPS voices)",
       "inputs": [], "frames": {}, "scene_time_limit_min": 600, "scenes": S, "checks": checks}
json.dump(job, open("engine/jobs/gps-film.json", "w"), ensure_ascii=False, indent=2)
os.makedirs("lab/gps", exist_ok=True)
json.dump({"chain": chain, "pinky": pinky, "gps_extra": gps_extra}, open("lab/gps/plan.json", "w"), ensure_ascii=False, indent=2)
print(len(S), "clips,", len(checks), "checks")
