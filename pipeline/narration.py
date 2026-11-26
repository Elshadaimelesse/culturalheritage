
"""
Wolkite Heritage Film - Narration Generator

Exports English or Amharic narration from storyboard.json.
Supports the actual project structure:
project, shots, end_card.
"""

import argparse
import json
import sys
from pathlib import Path

from dotenv import load_dotenv


# Project directories
ROOT = Path(__file__).resolve().parent.parent
STORYBOARD_FILE = ROOT / "storyboard.json"
OUTPUT_DIR = ROOT / "outputs" / "audio"

# Load environment variables
load_dotenv(ROOT / ".env")


def load_storyboard():
    """Load and validate the storyboard JSON."""

    if not STORYBOARD_FILE.exists():
        raise FileNotFoundError(
            f"Storyboard file not found: {STORYBOARD_FILE}"
        )

    try:
        with open(STORYBOARD_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

    except json.JSONDecodeError as error:
        raise ValueError(
            f"Invalid storyboard JSON: {error}"
        )

    if not isinstance(data, dict):
        raise ValueError("Storyboard must contain a JSON object.")

    if "shots" not in data:
        raise ValueError(
            "Storyboard must contain a 'shots' field."
        )

    if not isinstance(data["shots"], list):
        raise ValueError(
            "The 'shots' field must be a list."
        )

    if not data["shots"]:
        raise ValueError(
            "The storyboard does not contain any shots."
        )

    return data


def generate_narration(language="en"):
    """Generate narration text for English or Amharic."""

    storyboard = load_storyboard()

    language_fields = {
        "en": {
            "name": "English",
            "field": "subtitle_en"
        },
        "am": {
            "name": "Amharic",
            "field": "narration_am"
        }
    }

    if language not in language_fields:
        raise ValueError(
            "Unsupported language. Use 'en' or 'am'."
        )

    selected = language_fields[language]
    narration_field = selected["field"]
    language_name = selected["name"]

    shots = storyboard["shots"]
    project = storyboard.get("project", {})

    project_title = project.get(
        "title",
        "The Heritage of Wolkite"
    )

    project_title_am = project.get(
        "title_am",
        "የወልቂጤ ታሪክ"
    )

    narration_parts = []

    print("\n===================================")
    print(" WOLKITE HERITAGE FILM")
    print(" NARRATION GENERATOR")
    print("===================================")

    print(f"Project: {project_title}")
    print(f"Language: {language_name}")
    print(f"Total shots: {len(shots)}")

    print("-----------------------------------")

    total_duration = 0
    successful_shots = 0

    for index, shot in enumerate(shots, start=1):

        if not isinstance(shot, dict):
            print(
                f"WARNING: Shot {index} is not a valid object."
            )
            continue

        shot_id = shot.get(
            "id",
            f"shot_{index:02d}"
        )

        duration = shot.get(
            "duration_seconds",
            0
        )

        narration = shot.get(
            narration_field,
            ""
        )

        if not isinstance(narration, str) or not narration.strip():
            print(
                f"WARNING: Missing {language_name} narration "
                f"in {shot_id}"
            )
            continue

        narration = narration.strip()

        narration_parts.append(
            f"SHOT {index}: {shot_id}"
        )

        narration_parts.append(
            f"Duration: {duration} seconds"
        )

        narration_parts.append(
            narration
        )

        narration_parts.append("")

        total_duration += duration
        successful_shots += 1

        print(
            f"[OK] {shot_id} ({duration} seconds)"
        )

    if successful_shots == 0:
        raise ValueError(
            f"No narration found for language: {language_name}"
        )

    # Include the end card in the exported narration document.
    end_card = storyboard.get("end_card", {})

    if end_card:
        end_duration = end_card.get(
            "duration_seconds",
            0
        )

        end_text = end_card.get(
            "text_en" if language == "en" else "text_am",
            ""
        )

        if end_text:
            narration_parts.append("END CARD")
            narration_parts.append(
                f"Duration: {end_duration} seconds"
            )
            narration_parts.append(end_text)
            narration_parts.append("")

        total_duration += end_duration

    # Add project information.
    header = [
        "=" * 55,
        project_title if language == "en" else project_title_am,
        f"Language: {language_name}",
        f"Number of shots: {len(shots)}",
        f"Total duration: {total_duration} seconds",
        "=" * 55,
        ""
    ]

    return "\n".join(header + narration_parts).strip() + "\n"


def save_narration(content, language, output_path=None):
    """Save narration as a UTF-8 text file."""

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    if output_path:
        output_file = Path(output_path)

        if not output_file.is_absolute():
            output_file = ROOT / output_file
    else:
        output_file = (
            OUTPUT_DIR / f"narration_{language}.txt"
        )

    output_file.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    output_file.write_text(
        content,
        encoding="utf-8"
    )

    return output_file


def main():

    parser = argparse.ArgumentParser(
        description="Wolkite Heritage Film Narration Generator"
    )

    parser.add_argument(
        "--language",
        choices=["en", "am"],
        default="en",
        help="Narration language: en=English, am=Amharic"
    )

    parser.add_argument(
        "--output",
        default=None,
        help="Optional custom output file path"
    )

    args = parser.parse_args()

    try:

        narration = generate_narration(
            language=args.language
        )

        output_file = save_narration(
            narration,
            args.language,
            args.output
        )

        print("\n===================================")
        print(" NARRATION GENERATION SUCCESSFUL")
        print("===================================")

        print(f"Language: {args.language}")
        print(f"Output: {output_file}")

        print("\nNarration preview:\n")
        print(narration[:1000])

        print("\n===================================")

    except (FileNotFoundError, ValueError) as error:

        print("\nERROR:", error)
        sys.exit(1)

    except Exception as error:

        print("\nUNEXPECTED ERROR:", error)
        sys.exit(1)


if __name__ == "__main__":
    main()
