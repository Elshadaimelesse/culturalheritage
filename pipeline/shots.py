from pathlib import Path


def render_shots(storyboard: dict, keyframes: list[Path], out_dir: Path) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    clip_paths: list[Path] = []
    for shot, kf in zip(storyboard["shots"], keyframes):
        clip_path = out_dir / f"{shot['id']}_clip.mp4"
        # Replace with image-to-video / camera motion step using kf and shot["duration_sec"]
        clip_path.write_bytes(b"")
        clip_paths.append(clip_path)
    return clip_paths
