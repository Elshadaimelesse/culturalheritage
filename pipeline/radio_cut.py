
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

STORYBOARD_FILE = ROOT / "storyboard.json"

NARRATION_FILE = ROOT / "outputs" / "audio" / "narration.wav"
MUSIC_FILE = ROOT / "outputs" / "audio" / "placeholder_music.wav"
OUTPUT_FILE = ROOT / "outputs" / "video" / "phase1_radio_cut.mp4"


def run_command(command):
    subprocess.run(command, check=True)


def get_audio_duration(filename):
    result = subprocess.run(
        [
            "ffprobe",
            "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            str(filename)
        ],
        capture_output=True,
        text=True,
        check=True
    )

    return float(result.stdout.strip())


def main():
    if not NARRATION_FILE.exists():
        raise FileNotFoundError(
            "Narration file not found. Run narration.py first."
        )

    with open(STORYBOARD_FILE, "r", encoding="utf-8") as file:
        storyboard = json.load(file)

    target_duration = (
        sum(
            shot["duration_seconds"]
            for shot in storyboard["shots"]
        )
        + storyboard["end_card"]["duration_seconds"]
    )

    narration_duration = get_audio_duration(NARRATION_FILE)

    # Never cut off narration. If it is longer than the storyboard
    # target, the radio cut will preserve the full spoken narration.
    duration = max(target_duration, narration_duration)

    MUSIC_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    print("Creating quiet placeholder audio...")

    run_command([
        "ffmpeg",
        "-y",
        "-f", "lavfi",
        "-i",
        f"sine=frequency=110:sample_rate=24000:duration={duration}",
        "-af", "volume=0.025",
        "-c:a", "pcm_s16le",
        str(MUSIC_FILE)
    ])

    print("Mixing narration and placeholder audio...")

    filter_complex = (
        "[1:a]volume=1.0[voice];"
        "[2:a]volume=0.08[music];"
        "[voice][music]amix=inputs=2:"
        "duration=first:dropout_transition=0[a]"
    )

    run_command([
        "ffmpeg",
        "-y",
        "-f", "lavfi",
        "-i",
        f"color=c=black:s=1280x720:r=25:d={duration}",
        "-i", str(NARRATION_FILE),
        "-i", str(MUSIC_FILE),
        "-filter_complex", filter_complex,
        "-map", "0:v",
        "-map", "[a]",
        "-t", str(duration),
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        str(OUTPUT_FILE)
    ])

    print("\nPHASE 1 RADIO CUT CREATED")
    print("Output:", OUTPUT_FILE)
    print(f"Duration: {duration:.2f} seconds")


if __name__ == "__main__":
    main()
