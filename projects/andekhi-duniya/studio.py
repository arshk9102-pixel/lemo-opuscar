import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

MODULES = {
    "timeline": "sync_engine.py",
    "edit": "auto_editor.py",
    "audio": "audio_engine.py",
    "subtitles": "subtitle_engine.py",
    "qc": "quality_check.py",
}

def main():
    parser = argparse.ArgumentParser(
        description="Andekhi Duniya Cinematic Studio"
    )
    parser.add_argument(
        "task",
        choices=["timeline", "edit", "audio", "subtitles", "qc", "all"]
    )
    args = parser.parse_args()

    tasks = list(MODULES) if args.task == "all" else [args.task]

    for task in tasks:
        script = ROOT / MODULES[task]

        if not script.exists():
            print("Missing module:", script.name)
            sys.exit(1)

        print(f"\n===== RUNNING {task.upper()} =====")
        result = subprocess.run(
            [sys.executable, str(script)],
            cwd=ROOT.parent.parent
        )

        if result.returncode != 0:
            print("Stopped because this module failed:", task)
            sys.exit(result.returncode)

    print("\nStudio tasks finished.")

if __name__ == "__main__":
    main()
