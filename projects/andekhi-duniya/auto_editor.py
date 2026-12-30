import os
import json
import hashlib
import subprocess
from pathlib import Path

ROOT = Path("projects/andekhi-duniya")
CONFIG = ROOT / "EDITING_CONFIG.json"
PROJECT = ROOT / "project.json"

def run(cmd):
    subprocess.run(cmd, check=True)

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    if not PROJECT.exists():
        print("project.json nahi mila. Pehle project manifest banana hoga.")
        return

    data = json.loads(PROJECT.read_text(encoding="utf-8"))
    scenes = data.get("scenes", [])
    seen = set()
    clips = []

    for scene in scenes:
        path = Path(scene.get("clip", ""))
        if not path.is_file():
            print("Missing clip:", path)
            continue
        digest = sha256(path)
        if digest in seen:
            print("Duplicate clip skipped:", path)
            continue
        seen.add(digest)
        clips.append((path, float(scene.get("duration", 5))))

    if not clips:
        print("No usable clips found. Add video clips and update project.json.")
        return

    ROOT.joinpath("output").mkdir(exist_ok=True)
    list_file = ROOT / "output" / "concat.txt"
    with list_file.open("w", encoding="utf-8") as f:
        for path, _ in clips:
            safe = str(path.resolve()).replace("'", r"'\''")
            f.write("file '" + safe + "'\n")

    output = ROOT / "output" / "andekhi_preview.mp4"
    run([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0",
        "-i", str(list_file), "-c:v", "libx264",
        "-pix_fmt", "yuv420p", "-c:a", "aac",
        str(output)
    ])
    print("Export created:", output)

if __name__ == "__main__":
    main()
