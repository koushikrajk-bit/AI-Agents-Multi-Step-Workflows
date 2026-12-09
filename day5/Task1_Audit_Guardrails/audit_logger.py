
import json
import uuid
from datetime import datetime, timezone
from pathlib import Path


AUDIT_FILE = Path(__file__).parent / "audit_trail.jsonl"


def log_event(
    run_id,
    step,
    thought,
    action,
    action_input,
    observation,
    tokens=0
):
    """
    Record a workflow event.
    'thought' stores a brief decision summary, not private chain-of-thought.
    """

    event = {
        "run_id": run_id,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "step": step,
        "thought": thought,
        "action": action,
        "action_input": action_input,
        "observation": observation,
        "tokens": tokens
    }

    with AUDIT_FILE.open("a", encoding="utf-8") as file:
        file.write(json.dumps(event) + "\n")

    return event


def create_run_id():
    return f"run_{uuid.uuid4().hex[:12]}"


if __name__ == "__main__":
    run_id = create_run_id()

    log_event(
        run_id=run_id,
        step="input_validation",
        thought="Checking whether the uploaded file is a valid CSV.",
        action="validate_csv",
        action_input={"filename": "prospects.csv"},
        observation="CSV validation passed.",
        tokens=25
    )

    print("Audit event recorded successfully.")
    print("Run ID:", run_id)
    print("Audit file:", AUDIT_FILE)
