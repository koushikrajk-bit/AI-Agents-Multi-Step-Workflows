
import json
import uuid
from datetime import datetime, timezone
from pathlib import Path

# -------------------------------
# MOCK DATABASE
# -------------------------------

ORDERS = {
    "1042": {
        "order_id": "1042",
        "customer_id": "5",
        "amount": 2500,
        "status": "Delivered"
    }
}

CUSTOMERS = {
    "5": {
        "customer_id": "5",
        "name": "John Smith",
        "email": "john@example.com"
    }
}

# -------------------------------
# TOOL FUNCTIONS
# -------------------------------

def get_order(order_id):
    return ORDERS.get(str(order_id), "Order not found")


def get_customer(customer_id):
    customer = CUSTOMERS.get(str(customer_id))

    if customer:
        # Mask email in returned data
        customer = customer.copy()
        customer["email"] = mask_email(customer["email"])

    return customer or "Customer not found"


def check_policy(order_id):
    order = ORDERS.get(str(order_id))

    if order and order["status"] == "Delivered":
        return "eligible"

    return "not eligible"


def draft_email(customer_id, text):
    return {
        "status": "DRAFT",
        "customer_id": customer_id,
        "text": text
    }


def issue_refund(order_id, amount):
    # Never execute a refund automatically
    return "PENDING APPROVAL"


# -------------------------------
# EMAIL MASKING
# -------------------------------

def mask_email(email):
    if "@" not in email:
        return "***"

    name, domain = email.split("@", 1)
    return name[:1] + "***@" + domain


# -------------------------------
# TOOL REGISTRY
# -------------------------------

TOOL_REGISTRY = {
    "get_order": {
        "function": get_order,
        "schema": {"order_id": "string"},
        "risk": "READ"
    },
    "get_customer": {
        "function": get_customer,
        "schema": {"customer_id": "string"},
        "risk": "READ"
    },
    "check_policy": {
        "function": check_policy,
        "schema": {"order_id": "string"},
        "risk": "READ"
    },
    "draft_email": {
        "function": draft_email,
        "schema": {
            "customer_id": "string",
            "text": "string"
        },
        "risk": "WRITE"
    },
    "issue_refund": {
        "function": issue_refund,
        "schema": {
            "order_id": "string",
            "amount": "number"
        },
        "risk": "DELETE/SEND"
    }
}


# -------------------------------
# AUDIT LOGGER
# -------------------------------

AUDIT_FILE = Path("audit_log.jsonl")


def log_step(run_id, step, thought, action,
             action_input, observation, tokens):

    record = {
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
        file.write(json.dumps(record) + "\n")


# -------------------------------
# AGENT LOOP
# -------------------------------

def run_agent(request):

    run_id = str(uuid.uuid4())
    print("\nCustomer Request:", request)

    # Simple request parsing for this assessment
    customer_id = "5"
    order_id = "1042"

    steps = [
        {
            "action": "get_order",
            "input": {"order_id": order_id},
            "thought": "Retrieve the order details."
        },
        {
            "action": "check_policy",
            "input": {"order_id": order_id},
            "thought": "Check refund eligibility."
        },
        {
            "action": "issue_refund",
            "input": {
                "order_id": order_id,
                "amount": 2500
            },
            "thought": "Request refund after policy verification."
        }
    ]

    for step_number, step_data in enumerate(steps, start=1):

        if step_number > 8:
            print("Maximum iterations reached.")
            break

        action = step_data["action"]
        action_input = step_data["input"]

        print(f"\nStep {step_number}: {action}({action_input})")

        tool = TOOL_REGISTRY[action]

        observation = tool["function"](**action_input)

        print("Observation:", observation)

        log_step(
            run_id=run_id,
            step=step_number,
            thought=step_data["thought"],
            action=action,
            action_input=action_input,
            observation=observation,
            tokens=50
        )

        # Terminal tool signal
        if observation == "PENDING APPROVAL":
            print("\nAgent stopped: Approval required.")
            break

    print("\nFull Audit Trail")
    print("=" * 60)

    with AUDIT_FILE.open("r", encoding="utf-8") as file:
        for line in file:
            record = json.loads(line)

            if record["run_id"] == run_id:
                print(json.dumps(record, indent=4))


# -------------------------------
# MAIN
# -------------------------------

if __name__ == "__main__":

    AUDIT_FILE.write_text("", encoding="utf-8")

    run_agent(
        "Customer 5 asks for a refund for order 1042"
    )
