
# Week 6 - Day 1
# Task 4: Audit Log

import json
import uuid
import re
from datetime import datetime

LOG_FILE = "audit_log.jsonl"


# Mask sensitive information
def mask_sensitive(text):
    text = str(text)

    # Mask email addresses
    text = re.sub(
        r'[\w.-]+@[\w.-]+\.\w+',
        '[MASKED_EMAIL]',
        text
    )

    # Mask API keys
    text = re.sub(
        r'(api[_-]?key\s*[:=]\s*)[^\s,]+',
        r'\1[MASKED_KEY]',
        text,
        flags=re.IGNORECASE
    )

    return text


# Store every agent step
def log_step(run_id, step, thought, action,
             action_input, observation, tokens):

    record = {
        "run_id": run_id,
        "timestamp": datetime.now().isoformat(),
        "step": step,
        "thought": mask_sensitive(thought),
        "action": action,
        "action_input": mask_sensitive(
            json.dumps(action_input)
        ),
        "observation": mask_sensitive(observation),
        "tokens": tokens
    }

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(json.dumps(record) + "\n")


# Display complete audit trail
def get_run(run_id):

    print(f"\nAudit Trail for Run: {run_id}")

    with open(LOG_FILE, "r", encoding="utf-8") as file:

        records = [
            json.loads(line)
            for line in file
            if line.strip()
        ]

    run_records = [
        record for record in records
        if record["run_id"] == run_id
    ]

    for record in sorted(run_records, key=lambda x: x["step"]):
        print(json.dumps(record, indent=2))


# Run 1
run1 = str(uuid.uuid4())

log_step(
    run1, 1,
    "Searching company information",
    "search_company",
    {"name": "Zoho"},
    "Company found with 18000 employees",
    50
)

log_step(
    run1, 2,
    "Calculating employee percentage",
    "calculate",
    {"expression": "18000*0.15"},
    "Calculation result: 2700",
    30
)


# Run 2
run2 = str(uuid.uuid4())

log_step(
    run2, 1,
    "Checking weather",
    "get_weather",
    {"city": "Chennai"},
    "Sunny, 30 degrees",
    40
)


# Run 3
run3 = str(uuid.uuid4())

log_step(
    run3, 1,
    "Preparing an email",
    "send_email",
    {"to": "user@example.com", "body": "Hello"},
    "Email prepared using API_KEY=secret123",
    60
)


# Display verification
print("Three agent tasks logged successfully.")
print("Total runs:", 3)

get_run(run1)
