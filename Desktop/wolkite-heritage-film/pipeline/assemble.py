import json
from datetime import datetime, timezone
from pathlib import Path

from validate import validate_storyboard
from keyframes import generate_keyframes
from shots import render_shots
from music import generate_music
from narration import generate_narration

ROOT = Path(__file__).resolve().parent.parent


def log_run(entry: dict, log_path: Path = ROOT / "runs.jsonl") -> None:
    with log_path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")


def run_pipeline() -> None:
    run_id = datetime.now(timezone.utc).strftime("run_%Y%m%d_%H%M%S")
    work_dir = ROOT / "outputs" / run_id
    storyboard = validate_storyboard()

    keyframes = generate_keyframes(storyboard, work_dir / "keyframes")
    clips = render_shots(storyboard, keyframes, work_dir / "shots")
    music = generate_music(storyboard, work_dir / "audio")
    narrations = generate_narration(storyboard, work_dir / "audio")

    final_video = work_dir / "final_film.mp4"
    # Replace with ffmpeg muxing of clips + music + narrations
    final_video.write_bytes(b"")

    log_run({
        "run_id": run_id,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "stage": "assemble",
        "status": "success",
        "output": str(final_video.relative_to(ROOT)),
        "clips_count": len(clips),
        "narration_count": len(narrations),
        "music_track": str(music.relative_to(ROOT)),
    })
    print(f"Completed {run_id} -> {final_video}")


if __name__ == "__main__":
    run_pipeline()
