
import json
from pathlib import Path
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent

STORYBOARD_FILE = ROOT / "storyboard.json"
SCHEMA_FILE = ROOT / "schema" / "storyboard.schema.json"


def main():
    with open(STORYBOARD_FILE, "r", encoding="utf-8") as f:
        storyboard = json.load(f)

    with open(SCHEMA_FILE, "r", encoding="utf-8") as f:
        schema = json.load(f)

    validator = Draft202012Validator(schema)
    errors = sorted(
        validator.iter_errors(storyboard),
        key=lambda error: list(error.path)
    )

    if errors:
        print("STORYBOARD VALIDATION FAILED")

        for error in errors:
            location = ".".join(str(x) for x in error.path)
            print(f"{location}: {error.message}")

        raise SystemExit(1)

    shots = storyboard["shots"]

    scene_duration = sum(
        shot["duration_seconds"] for shot in shots
    )

    end_card_duration = storyboard["end_card"]["duration_seconds"]
    total_duration = scene_duration + end_card_duration

    expected_duration = storyboard["project"]["target_duration_seconds"]

    if total_duration != expected_duration:
        raise SystemExit(
            f"Duration mismatch: expected {expected_duration}, "
            f"calculated {total_duration}"
        )

    if not 60 <= total_duration <= 90:
        raise SystemExit("Film must be between 60 and 90 seconds.")

    print("\nSTORYBOARD VALIDATION SUCCESSFUL")
    print(f"Number of shots: {len(shots)}")
    print(f"Scene duration: {scene_duration} seconds")
    print(f"End card duration: {end_card_duration} seconds")
    print(f"Total duration: {total_duration} seconds")


if __name__ == "__main__":
    main()
