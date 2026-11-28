"""Manzi Engine lip-sync stage: LatentSync 1.5 (ByteDance, Apache 2.0) redraws the mouth of a talking clip so it
follows the clip's own voice line. Runs in its own Python 3.10 environment after the video engine has exited.

usage: python lipsync_stage.py <job.json> <out_dir> <work_dir>
The job lists {"lipsync": [{"file": "<clip>.mp4", "audio": "<optional other clip/wav for the voice>",
                            "steps": 20, "guidance": 1.5}]}
For every item it writes <clip stem>_ls.mp4 (same audio, mouth re-drawn) and lipsync.json (what worked, how long).
"""
import glob
import json
import os
import subprocess
import sys
import time

job_path, OUT, WORK = sys.argv[1], sys.argv[2], sys.argv[3]
JOB = json.load(open(job_path))
LS = os.path.join(WORK, "LatentSync")


def find(name):
    p = os.path.join(OUT, name)
    if os.path.exists(p):
        return p
    hits = glob.glob(f"/kaggle/input/**/{name}", recursive=True)
    return hits[0] if hits else None


def sh(cmd, **kw):
    print("$", " ".join(cmd) if isinstance(cmd, list) else cmd, flush=True)
    return subprocess.run(cmd, check=True, **kw)


report = []
os.makedirs(os.path.join(WORK, "ls_tmp"), exist_ok=True)
for it in JOB.get("lipsync", []):
    src = find(it["file"])
    rec = {"file": it["file"]}
    if not src:
        rec["error"] = "clip not found"; report.append(rec); continue
    stem = os.path.splitext(os.path.basename(it["file"]))[0]
    tmp = os.path.join(WORK, "ls_tmp", stem)
    os.makedirs(tmp, exist_ok=True)
    v25, wav = os.path.join(tmp, "in25.mp4"), os.path.join(tmp, "voice.wav")
    asrc = find(it["audio"]) if it.get("audio") else src
    t0 = time.time()
    try:
        sh(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-an", "-vf", "fps=25", "-c:v", "libx264", "-crf", "14", v25])
        sh(["ffmpeg", "-y", "-loglevel", "error", "-i", asrc, "-vn", "-ac", "1", "-ar", "16000", wav])
        out = os.path.join(OUT, f"{stem}_ls.mp4")
        sh([sys.executable, "-m", "scripts.inference",
            "--unet_config_path", "configs/unet/stage2.yaml",
            "--inference_ckpt_path", "checkpoints/latentsync_unet.pt",
            "--inference_steps", str(it.get("steps", 20)), "--guidance_scale", str(it.get("guidance", 1.5)),
            "--enable_deepcache", "--video_path", v25, "--audio_path", wav, "--video_out_path", out,
            "--temp_dir", os.path.join(tmp, "t")], cwd=LS)
        rec.update({"out": os.path.basename(out), "ok": os.path.exists(out)})
    except Exception as e:
        rec["error"] = repr(e)
    rec["secs"] = round(time.time() - t0)
    report.append(rec)
    print(("✅ " if rec.get("ok") else "❌ ") + json.dumps(rec), flush=True)
    with open(os.path.join(OUT, "lipsync.json"), "w") as f:
        json.dump(report, f, indent=2)
print(f"✅ lip-sync: {sum(1 for r in report if r.get('ok'))}/{len(report)} clips", flush=True)
