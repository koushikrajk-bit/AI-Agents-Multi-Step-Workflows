
import unittest
import csv
import tempfile
from pathlib import Path


# CSV validation
def validate_csv(file_path):
    path = Path(file_path)

    if path.suffix.lower() != ".csv" or not path.exists():
        return False

    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        required = {"company", "contact_name", "business_email"}

        if not required.issubset(set(reader.fieldnames or [])):
            return False

        return any(reader)


# Risk enforcement
def enforce_risk(risk_level, approved=False):
    if risk_level == "HIGH" and not approved:
        return "BLOCKED"

    if risk_level == "MEDIUM" and not approved:
        return "REVIEW_REQUIRED"

    return "ALLOWED"


# Workflow state machine
def transition_state(current_state, new_state):
    allowed = {
        "DRAFT": ["APPROVED", "REJECTED"],
        "APPROVED": ["SENT"],
        "REJECTED": [],
        "SENT": []
    }

    if new_state in allowed.get(current_state, []):
        return new_state

    raise ValueError("Invalid workflow transition")


class WorkflowTests(unittest.TestCase):

    def test_valid_csv(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "valid.csv"

            with open(path, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(["company", "contact_name", "business_email"])
                writer.writerow(["Acme", "John", "john@acme.com"])

            self.assertTrue(validate_csv(path))

    def test_invalid_csv(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "invalid.csv"
            path.write_text("company,name\nAcme,John", encoding="utf-8")

            self.assertFalse(validate_csv(path))

    def test_high_risk_requires_approval(self):
        self.assertEqual(enforce_risk("HIGH"), "BLOCKED")
        self.assertEqual(enforce_risk("HIGH", True), "ALLOWED")

    def test_medium_risk_requires_review(self):
        self.assertEqual(enforce_risk("MEDIUM"), "REVIEW_REQUIRED")

    def test_low_risk_allowed(self):
        self.assertEqual(enforce_risk("LOW"), "ALLOWED")

    def test_valid_state_transition(self):
        self.assertEqual(
            transition_state("DRAFT", "APPROVED"),
            "APPROVED"
        )

    def test_invalid_state_transition(self):
        with self.assertRaises(ValueError):
            transition_state("DRAFT", "SENT")


if __name__ == "__main__":
    unittest.main(verbosity=2)
