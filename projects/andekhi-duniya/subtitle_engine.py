import re
from pathlib import Path

ROOT = Path("projects/andekhi-duniya")
SCRIPT = ROOT / "voiceover" / "script.txt"
OUTPUT = ROOT / "subtitles" / "hindi_subtitles.srt"

def main():
    if not SCRIPT.exists():
        print("Pehle script.txt mein Hindi narration daalni hogi.")
        return

    text = SCRIPT.read_text(encoding="utf-8").strip()
    sentences = [s.strip() for s in re.split(r'(?<=[।!?])\s+', text) if s.strip()]

    def timestamp(seconds):
        ms = int(seconds * 1000)
        h, ms = divmod(ms, 3600000)
        m, ms = divmod(ms, 60000)
        s, ms = divmod(ms, 1000)
        return f"{h:02}:{m:02}:{s:02},{ms:03}"

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", encoding="utf-8") as f:
        for i, sentence in enumerate(sentences):
            start = i * 4
            end = start + 4
            f.write(f"{i+1}\n{timestamp(start)} --> {timestamp(end)}\n{sentence}\n\n")

    print("Subtitle draft created:", OUTPUT)
    print("WARNING: Fixed 4-second timing is only a draft, not verified speech sync.")

if __name__ == "__main__":
    main()
