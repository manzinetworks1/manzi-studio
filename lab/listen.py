"""Whisper (large-v3, Hindi) transcripts with timestamps for clips in a release. python lab/listen.py <tag> <file> ..."""
import json, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel
tag, files = sys.argv[1], sys.argv[2:]
rel = json.loads(subprocess.run(["gh", "api", f"repos/manzinetworks1/manzi-studio/releases/tags/{tag}"], capture_output=True, text=True, check=True).stdout)
ids = {a["name"]: a["id"] for a in rel["assets"]}
m = WhisperModel("large-v3", device="cpu", compute_type="int8")
for f in files:
    open(f, "wb").write(subprocess.run(["gh", "api", "-H", "Accept: application/octet-stream", f"repos/manzinetworks1/manzi-studio/releases/assets/{ids[f]}"], capture_output=True, check=True).stdout)
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    segs, _ = m.transcribe(np.frombuffer(pcm, np.float32), language="hi", beam_size=5, vad_filter=False, word_timestamps=True)
    print(f"== {f}")
    for s in segs:
        print(f"  {s.start:6.2f}-{s.end:6.2f}  {s.text.strip()}")
    sys.stdout.flush()
