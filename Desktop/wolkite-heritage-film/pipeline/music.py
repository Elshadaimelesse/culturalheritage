from pathlib import Path


def generate_music(storyboard: dict, out_dir: Path) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    music_path = out_dir / "score.wav"
    total_duration = sum(s["duration_sec"] for s in storyboard["shots"])
    moods = [s.get("music_mood", "ambient") for s in storyboard["shots"]]
    # Replace with music generation API using total_duration and moods
    music_path.write_bytes(b"")
    return music_path
