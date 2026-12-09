
from pathlib import Path

from audit_logger import create_run_id, log_event
from input_guard import validate_csv
from output_guard import check_output
from rate_limiter import RateLimiter


def run_workflow():
    run_id = create_run_id()
    limiter = RateLimiter(max_requests=5, window_seconds=60)

    user_id = "sales_user_1"

    print("\n=== DAY 5 TASK 1: AUDIT AND GUARDRAILS ===")
    print("Run ID:", run_id)

    # 1. Rate limit check
    if not limiter.allow_request(user_id):
        print("Workflow blocked: rate limit exceeded.")
        return

    # 2. CSV input validation
    csv_file = Path(__file__).parent / "test_prospects.csv"
    valid, message = validate_csv(csv_file)

    log_event(
        run_id,
        "input_validation",
        "Validating uploaded prospect CSV.",
        "validate_csv",
        {"filename": csv_file.name},
        message,
        tokens=20
    )

    print("\nINPUT GUARD:", "PASSED" if valid else "BLOCKED")
    print(message)

    if not valid:
        return

    # 3. Prospect research
    research = (
        "Acme Technologies develops cloud software "
        "and AI solutions."
    )

    log_event(
        run_id,
        "research",
        "Using available prospect research.",
        "read_research",
        {"company": "Acme Technologies"},
        "Research loaded successfully.",
        tokens=30
    )

    # 4. Draft validation
    email = (
        "Hello John Smith, "
        "I noticed Acme Technologies develops cloud software "
        "and AI solutions. "
        "Would you be interested in a discussion?"
    )

    passed, messages = check_output(
        email,
        research,
        contact_name="John Smith"
    )

    log_event(
        run_id,
        "output_validation",
        "Checking draft for PII and unsupported content.",
        "validate_email",
        {"draft": "Acme test draft"},
        "; ".join(messages),
        tokens=25
    )

    print("\nOUTPUT GUARD:", "PASSED" if passed else "BLOCKED")

    for item in messages:
        print(item)

    if passed:
        print("\nWorkflow completed safely.")
    else:
        print("\nWorkflow stopped by output guard.")


if __name__ == "__main__":
    run_workflow()
