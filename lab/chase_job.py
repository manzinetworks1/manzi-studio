"""Chai-tin chase: continuous-take test job (version A chain + old-style parts + 8-step sound test).
Usage: python chase_job.py <still png in repo> <run id>"""
import json, sys

STILL, RUN = sys.argv[1], sys.argv[2]
LOOK = ("Film look: photorealistic live-action Indian feature film, shot on a cinema camera with anamorphic lenses, warm evening "
        "light from hanging yellow bulbs, natural skin texture, subtle film grain. Upright, widescreen 16:9 film frame. Nobody "
        "looks into the camera lens. No text, no captions, no logos, no signboards, no readable letters anywhere.")
RAJU = ("Raju (35, chai-stall owner: round face, thick black moustache, wheatish-brown skin, short black hair, stocky build, "
        "plain white kurta, orange gamchha towel over his left shoulder)")
PAPPU = ("Pappu (22, thin: narrow clean-shaven face, dusky brown skin, bright yellow T-shirt, blue cap turned backwards)")
LANE = ("a narrow, crowded Indian vegetable-market lane in the evening: vegetable crates, jute sacks, hanging yellow bulbs, "
        "shoppers along the sides, and a red brick wall closing off the far end of the lane")
ONLY = "Only these two men are the main characters; shoppers stay in the background."

P = [
    dict(id="p1", secs=8,
         scene=(f"One continuous handheld shot in {LANE}. At his chai stall on the left, {RAJU} pours tea from a steel kettle. "
                f"At the counter, {PAPPU} suddenly grabs the dented steel cash tin from the counter, hugs it to his chest and "
                "sprints away down the lane towards the far brick wall. Raju drops the kettle, shouts after him, then runs out "
                "from behind the stall and chases him. The camera swings to follow them running down the lane, Pappu a few "
                f"steps ahead. {ONLY} {LOOK}"),
         line="अरे! रुक! चोर… चोर!", speaker="Raju",
         sound="Market ambience, a kettle clattering on the ground, running footsteps, Raju's loud angry male Hindi voice"),
    dict(id="p2", secs=8,
         scene=(f"One continuous handheld tracking shot, following from behind and slightly to the side, in {LANE}. Already in "
                f"full sprint: {PAPPU}, clutching a steel cash tin, runs ahead; {RAJU} runs a few steps behind him. Pappu knocks "
                "over a basket of onions, onions roll across the ground, Raju jumps over them; shoppers step aside to the walls. "
                "The gap between them closes and the red brick wall at the end of the lane comes closer. Both keep running "
                f"the whole time. {ONLY} {LOOK}"),
         line="", speaker=None,
         sound="Running footsteps, heavy breathing, onions thudding and rolling, shoppers shouting in surprise, no clear words"),
    dict(id="p3", secs=10,
         scene=(f"One continuous handheld shot at the end of {LANE}. Still running, {PAPPU} reaches the red brick wall at the end "
                f"of the lane and has nowhere to go; {RAJU} catches him by the collar of his yellow T-shirt and pushes him back "
                "against the wall. They scuffle briefly, the steel cash tin falls and coins scatter and roll on the ground. "
                "Pappu, pinned to the wall and panting, raises his hands, faces Raju in three-quarter view and pleads; Raju "
                f"holds his collar and listens, breathing hard. {ONLY} {LOOK}"),
         line="छोड़ो भैया… गलती हो गई!", speaker="Pappu",
         sound="Scuffle, a metal tin clanging, coins jingling and rolling, heavy breathing, Pappu's young male Hindi voice pleading"),
    dict(id="p4", secs=8,
         scene=(f"One continuous handheld shot at the red brick wall at the end of {LANE}. {RAJU} keeps holding {PAPPU} by the "
                "collar against the wall, both panting; coins lie scattered on the ground. Raju, face in three-quarter view, "
                "turns to Pappu and speaks angrily and clearly, with crisp mouth movements; Pappu looks back at him, ashamed "
                f"and silent. {ONLY} {LOOK}"),
         line="गलती? पूरे दिन की कमाई थी ये!", speaker="Raju",
         sound="Distant market ambience, heavy breathing, Raju's angry, hurt male Hindi voice"),
]


def scene(p, **kw):
    sc = {"id": p["id"], "kind": "scene", "seed": 5120700 + int(p["id"][1]), "scene": p["scene"], "dialogue": p["line"],
          "language": "Hindi", "sound": p["sound"], "aspect": "16:9 Landscape", "duration": f"{p['secs']} s",
          "preview": "544p", "preview_fallback": ["480p", "384p"]}
    sc.update(kw)
    return sc


scenes = []
for i, p in enumerate(P):  # version A: one continuous take
    kw = {"id": f"a-{p['id']}"}
    if i == 0:
        kw["start_image"] = "still"
    else:
        kw.update(continue_clip=f"a-{P[i - 1]['id']}", overlap=18)
    scenes.append(scene(p, **kw))
scenes.append(scene(P[3], id="a-p4-8steps", continue_clip="a-p3", overlap=18, steps=8))  # sound test
for i, p in enumerate(P):  # old style: separate clips, each from the last picture of the one before
    kw = {"id": f"o-{p['id']}", "save_frame": True, "frame_time": "end"}
    kw["start_image"] = "still" if i == 0 else f"o-{P[i - 1]['id']}"
    scenes.append(scene(p, **kw))

job = {"run_id": RUN, "purpose": "Continuous-scene test: chai-tin chase, version A (chained) vs old style, + 8-step sound test",
       "inputs": [{"repo_file": STILL, "file": "chase-still.png"}], "frames": {"still": "chase-still.png"},
       "scene_time_limit_min": 200, "scenes": scenes}
json.dump(job, open(f"engine/jobs/{RUN}.json", "w"), ensure_ascii=False, indent=2)
print(len(scenes), "clips")
