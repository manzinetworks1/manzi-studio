"""Manzi Engine on Modal (second engine, for when Kaggle is queued).

Runs the same built job script as Kaggle (build/manzi_engine.py from engine/build_kernel.py) on 2x NVIDIA L4 in a
Modal container that looks like Kaggle's (/kaggle/tmp, /kaggle/working, /kaggle/input), then brings the output
folder back to GitHub, where engine/collect.py publishes it as the usual engine-<run>-<date> release.

    modal run engine/modal_app.py --build build --inputs staged_inputs --out engine_out

Cost safety: nothing is kept in Modal storage (no Volumes): weights are downloaded fresh each run and the
container is deleted at the end. The account has a $29 usage limit and a $0 spend limit.
"""
import io
import os
import tarfile

import modal

app = modal.App("manzi-engine")

image = (
    modal.Image.debian_slim(python_version="3.13")
    .apt_install("ffmpeg", "git", "curl", "build-essential", "libgl1", "libglib2.0-0")
    .pip_install("torch", "torchvision", "torchaudio", index_url="https://download.pytorch.org/whl/cu128")
    .pip_install(  # what Kaggle's image already has and the H3 path / our stages import
        "numpy<2.3", "scipy", "pillow", "opencv-python-headless", "einops", "safetensors", "imageio", "imageio-ffmpeg",
        "av", "psutil", "tqdm", "requests", "soundfile", "librosa", "ftfy", "regex", "rotary-embedding-torch",
        "matplotlib", "pandas", "omegaconf", "numba", "uv", "triton", "tiktoken", "protobuf", "huggingface_hub",
    )
)


@app.function(image=image, gpu="L4:2", cpu=8, memory=49152, ephemeral_disk=512 * 1024, timeout=4 * 3600)
def run_engine(script: str, inputs: dict) -> bytes:
    import subprocess
    import sys

    for d in ("/kaggle/tmp", "/kaggle/working", "/kaggle/input/manzi-latents"):
        os.makedirs(d, exist_ok=True)
    for name, data in inputs.items():
        with open(os.path.join("/kaggle/input/manzi-latents", name), "wb") as f:
            f.write(data)
    with open("/kaggle/working/manzi_engine.py", "w", encoding="utf-8") as f:
        f.write(script)
    log = open("/kaggle/working/manzi_out_log.txt", "w")
    p = subprocess.Popen([sys.executable, "-u", "/kaggle/working/manzi_engine.py"], cwd="/kaggle/working",
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    for line in p.stdout:
        print(line, end="", flush=True)
        log.write(line)
    p.wait()
    log.close()
    os.makedirs("/kaggle/working/manzi_out", exist_ok=True)
    os.replace("/kaggle/working/manzi_out_log.txt", "/kaggle/working/manzi_out/manzi-engine.log")
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w") as tar:
        tar.add("/kaggle/working/manzi_out", arcname="manzi_out")
    return buf.getvalue()


@app.local_entrypoint()
def main(build: str = "build", inputs: str = "", out: str = "engine_out"):
    script = open(os.path.join(build, "manzi_engine.py"), encoding="utf-8").read()
    files = {}
    if inputs and os.path.isdir(inputs):
        for n in os.listdir(inputs):
            if n != "dataset-metadata.json":
                files[n] = open(os.path.join(inputs, n), "rb").read()
    print(f"Sending the job to Modal (2x L4) with {len(files)} input file(s)")
    data = run_engine.remote(script, files)
    os.makedirs(out, exist_ok=True)
    with tarfile.open(fileobj=io.BytesIO(data)) as tar:
        tar.extractall(out)
    print(f"✅ results in {out}/manzi_out")
