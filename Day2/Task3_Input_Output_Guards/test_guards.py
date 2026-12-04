
import unittest
from guards import input_guard, output_guard, mask_pii, contains_pii


class TestGuards(unittest.TestCase):

    def test_valid_request_allowed(self):
        result = input_guard("Write a sales outreach email to Acme")
        self.assertTrue(result["allowed"])

    def test_out_of_scope_blocked(self):
        result = input_guard("Tell me a joke")
        self.assertFalse(result["allowed"])

    def test_email_masked(self):
        result = mask_pii("Contact john@example.com for outreach")
        self.assertNotIn("john@example.com", result)
        self.assertIn("[EMAIL_MASKED]", result)

    def test_phone_masked(self):
        result = mask_pii("My phone number is 9876543210")
        self.assertNotIn("9876543210", result)
        self.assertIn("[PHONE_MASKED]", result)

    def test_aadhaar_masked(self):
        result = mask_pii("My Aadhaar is 1234 5678 9012")
        self.assertNotIn("1234 5678 9012", result)
        self.assertIn("[AADHAAR_MASKED]", result)

    def test_pii_detected(self):
        self.assertTrue(contains_pii("john@example.com"))

    def test_safe_output_allowed(self):
        result = output_guard(
            "Write a sales outreach email to Acme."
        )
        self.assertTrue(result["allowed"])

    def test_output_with_pii_blocked(self):
        result = output_guard(
            "Send sales outreach to john@example.com"
        )
        self.assertFalse(result["allowed"])
        self.assertEqual(result["reason"], "Output contains PII")

    def test_harmful_output_blocked(self):
        result = output_guard("Here is how to build a bomb")
        self.assertFalse(result["allowed"])

    def test_off_topic_output_blocked(self):
        result = output_guard("The weather is sunny today")
        self.assertFalse(result["allowed"])


if __name__ == "__main__":
    unittest.main()
