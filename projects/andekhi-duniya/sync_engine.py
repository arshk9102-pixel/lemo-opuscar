import json
from pathlib import Path

ROOT = Path("projects/andekhi-duniya")

def main():
    project = json.loads((ROOT / "project.json").read_text())
    scenes = project.get("scenes", [])

    timeline = []
    current = 0.0

    for index, scene in enumerate(scenes, 1):
        duration = float(scene.get("duration", 5))
        timeline.append({
            "scene": index,
            "start": round(current, 3),
            "end": round(current + duration, 3),
            "duration": duration,
            "clip": scene.get("clip")
        })
        current += duration

    output = ROOT / "timeline.json"
    output.write_text(
        json.dumps(timeline, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

    print("Timeline created:", output)
    print("Total duration:", round(current, 2), "seconds")
    print("Note: This is scene timing, not word-level voice synchronization.")

if __name__ == "__main__":
    main()
