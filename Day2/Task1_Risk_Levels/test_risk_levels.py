
import unittest
from risk_levels import execute_tool, tools


class TestRiskLevels(unittest.TestCase):

    def test_all_tools_classified(self):
        self.assertEqual(len(tools), 8)

    def test_read_tool_executes(self):
        result = execute_tool("search_customer")
        self.assertIn("SUCCESS", result)

    def test_write_tool_executes(self):
        result = execute_tool("update_phone")
        self.assertIn("SUCCESS", result)

    def test_delete_send_blocked_without_approval(self):
        result = execute_tool("delete_customer", approved=False)
        self.assertIn("PENDING", result)

    def test_email_blocked_without_approval(self):
        result = execute_tool("send_email", approved=False)
        self.assertIn("PENDING", result)

    def test_delete_send_executes_with_approval(self):
        result = execute_tool("delete_customer", approved=True)
        self.assertIn("SUCCESS", result)

    def test_unknown_tool_blocked(self):
        result = execute_tool("unknown_tool")
        self.assertIn("Error", result)


if __name__ == "__main__":
    unittest.main()
