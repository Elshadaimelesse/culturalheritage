# Architecture

1. **Storyboard Definition (`storyboard.json`) & Validation (`schema/storyboard.schema.json`, `pipeline/validate.py`)**
2. **Media Generation (`pipeline/`)**:
   - `keyframes.py`: Generates still keyframes per shot prompt.
   - `shots.py`: Animates keyframes into video clips per shot duration.
   - `music.py`: Generates background score matching total runtime and mood tags.
   - `narration.py`: Synthesizes spoken narration per shot.
3. **Assembly & Telemetry (`pipeline/assemble.py`)**: Writes run artifacts under `outputs/<run_id>/` and appends run records to `runs.jsonl`.
