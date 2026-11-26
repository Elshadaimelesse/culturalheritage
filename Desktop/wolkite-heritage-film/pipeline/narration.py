from pathlib import Path


def generate_narration(storyboard: dict, out_dir: Path) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    voice_paths: list[Path] = []
    for shot in storyboard["shots"]:
        vo_path = out_dir / f"{shot['id']}_vo.wav"
        # Replace with TTS synthesis using shot["narration"]
        vo_path.write_bytes(b"")
        voice_paths.append(vo_path)
    return voice_paths
