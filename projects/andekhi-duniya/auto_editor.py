import os
import json
import hashlib
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).parent
CONFIG_FILE = BASE_DIR / "EDITING_CONFIG.json"


def run_command(command):
    print("Running:", " ".join(map(str, command)))
    subprocess.run(command, check=True)


def check_ffmpeg():
    try:
        subprocess.run(
            ["ffmpeg", "-version"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=True
        )
        return True
    except Exception:
        print("ERROR: FFmpeg installed nahi hai.")
        return False


def validate_video(video):
    if not video.exists():
        raise FileNotFoundError(f"Video nahi mila: {video}")

    result = subprocess.run(
        [
            "ffprobe", "-v", "error",
            "-show_entries", "format=duration",
            "-of", "json", str(video)
        ],
        capture_output=True,
        text=True,
        check=True
    )

    duration = float(json.loads(result.stdout)["format"]["duration"])

    if duration <= 0:
        raise ValueError(f"Invalid video: {video}")

    return duration


def get_video_info(video):
    result = subprocess.run(
        [
            "ffprobe", "-v", "error",
            "-select_streams", "v:0",
            "-show_entries", "stream=width,height",
            "-of", "json", str(video)
        ],
        capture_output=True,
        text=True,
        check=True
    )

    streams = json.loads(result.stdout).get("streams", [])
    if not streams:
        raise ValueError(f"Video stream nahi mila: {video}")

    return streams[0]["width"], streams[0]["height"]


def create_video(clips, output, width=1920, height=1080, fps=24):
    if not clips:
        raise ValueError("Koi video clips nahi mile.")

    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)

    for clip in clips:
        validate_video(Path(clip))

    temp_files = []

    try:
        for index, clip in enumerate(clips):
            clip = Path(clip)
            temp = output.parent / f"temp_{index:03d}.mp4"
            temp_files.append(temp)

            command = [
                "ffmpeg", "-y", "-i", str(clip),
                "-vf",
                f"scale={width}:{height}:force_original_aspect_ratio=decrease,"
                f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2,"
                f"fps={fps},format=yuv420p",
                "-c:v", "libx264",
                "-preset", "medium",
                "-crf", "18",
                "-an",
                str(temp)
            ]
            run_command(command)

        concat_file = output.parent / "concat_list.txt"

        with open(concat_file, "w", encoding="utf-8") as file:
            for temp in temp_files:
                safe_path = temp.resolve().as_posix().replace("'", "'\\''")
                file.write(f"file '{safe_path}'\n")

        run_command([
            "ffmpeg", "-y",
            "-f", "concat",
            "-safe", "0",
            "-i", str(concat_file),
            "-c", "copy",
            str(output)
        ])

        print(f"SUCCESS: Video created: {output}")

    finally:
        for temp in temp_files:
            if temp.exists():
                temp.unlink()


def main():
    if not check_ffmpeg():
        return

    print("ANDEKHI DUNIYA VIDEO ENGINE")
    print("Professional video assembly started.")

    project_file = BASE_DIR / "project.json"

    if not project_file.exists():
        print("project.json nahi mila.")
        return

    with open(project_file, "r", encoding="utf-8") as file:
        project = json.load(file)

    clips = []

    for scene in project.get("scenes", []):
        clip = scene.get("clip")
        if clip:
            clip_path = BASE_DIR / clip
            if clip_path.exists():
                clips.append(clip_path)
            else:
                print(f"Missing clip: {clip_path}")

    if not clips:
        print("Abhi koi usable video clips nahi mile.")
        return

    create_video(
        clips,
        BASE_DIR / "output" / "andekhi_duniya_master.mp4"
    )


if __name__ == "__main__":
    main()
