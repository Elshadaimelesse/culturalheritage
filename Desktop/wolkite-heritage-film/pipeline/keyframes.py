from pathlib import Path


def generate_keyframes(storyboard: dict, out_dir: Path) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    paths: list[Path] = []
    for shot in storyboard["shots"]:
        keyframe_path = out_dir / f"{shot['id']}_keyframe.png"
        # Replace with image generation model call using shot["prompt"]
        keyframe_path.write_bytes(b"")
        paths.append(keyframe_path)
    return paths
