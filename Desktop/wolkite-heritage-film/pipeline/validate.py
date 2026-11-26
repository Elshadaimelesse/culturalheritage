import json
from pathlib import Path
from jsonschema import validate

ROOT = Path(__file__).resolve().parent.parent


def validate_storyboard(
    storyboard_path: Path = ROOT / "storyboard.json",
    schema_path: Path = ROOT / "schema" / "storyboard.schema.json",
) -> dict:
    storyboard = json.loads(storyboard_path.read_text(encoding="utf-8"))
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    validate(instance=storyboard, schema=schema)
    return storyboard


if __name__ == "__main__":
    data = validate_storyboard()
    print(f"Valid storyboard: '{data['title']}' ({len(data['shots'])} shots)")
