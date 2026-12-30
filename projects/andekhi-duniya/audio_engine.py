import subprocess
from pathlib import Path

ROOT = Path("projects/andekhi-duniya")
VIDEO = ROOT / "output" / "andekhi_preview.mp4"
VOICE = ROOT / "voiceover" / "voiceover.mp3"
MUSIC = ROOT / "assets" / "background_music.mp3"
OUTPUT = ROOT / "output" / "andekhi_final_audio.mp4"

def main():
    for file in (VIDEO, VOICE, MUSIC):
        if not file.exists():
            print("Required file missing:", file)
            return

    command = [
        "ffmpeg", "-y",
        "-i", str(VIDEO),
        "-i", str(VOICE),
        "-stream_loop", "-1", "-i", str(MUSIC),
        "-filter_complex",
        "[1:a]volume=1.0[voice];"
        "[2:a]volume=0.16[music];"
        "[voice][music]amix=inputs=2:duration=first:dropout_transition=2[a]",
        "-map", "0:v",
        "-map", "[a]",
        "-c:v", "copy",
        "-c:a", "aac",
        "-shortest",
        str(OUTPUT)
    ]

    subprocess.run(command, check=True)
    print("Audio export created:", OUTPUT)

if __name__ == "__main__":
    main()
