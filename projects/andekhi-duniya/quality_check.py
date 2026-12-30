import json
import subprocess
from pathlib import Path

ROOT = Path("projects/andekhi-duniya")

def check(name, condition):
    print(f"{'PASS' if condition else 'FAIL'}: {name}")

def main():
    print("\nANDEKHI DUNIYA — QUALITY CONTROL\n")

    check("Project manifest", (ROOT / "project.json").exists())
    check("Editing configuration", (ROOT / "EDITING_CONFIG.json").exists())
    check("Director engine", (ROOT / "PRO_CINEMATIC_DIRECTOR_ENGINE.md").exists())
    check("Auto editor", (ROOT / "auto_editor.py").exists())
    check("Sync engine", (ROOT / "sync_engine.py").exists())
    check("Audio engine", (ROOT / "audio_engine.py").exists())
    check("Subtitle engine", (ROOT / "subtitle_engine.py").exists())

    try:
        json.loads((ROOT / "project.json").read_text(encoding="utf-8"))
        check("Project JSON validity", True)
    except Exception:
        check("Project JSON validity", False)

    try:
        subprocess.run(["ffmpeg", "-version"], capture_output=True, check=True)
        check("FFmpeg availability", True)
    except Exception:
        check("FFmpeg availability", False)

    print("\nNote: Actual video quality and voice synchronization are not verified.")

if __name__ == "__main__":
    main()
