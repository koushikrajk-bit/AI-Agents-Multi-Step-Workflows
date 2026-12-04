
import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient
from approval_flow import app, get_connection

client = TestClient(app)


class TestApprovalFlow(unittest.TestCase):

    def setUp(self):
        conn = get_connection()
        conn.execute("DELETE FROM pending_actions")
        conn.execute("DELETE FROM agent_runs")
        conn.commit()
        conn.close()

    @patch("approval_flow.send_email")
    def test_approval_path(self, mock_email):

        mock_email.return_value = "Email successfully sent to a@x.com"

        response = client.post("/agent/run?to=a@x.com")
        data = response.json()

        action_id = data["action_id"]
        run_id = data["run_id"]

        self.assertEqual(data["status"], "PENDING")
        mock_email.assert_not_called()

        response = client.post(
            f"/pending-actions/{action_id}/approve"
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "APPROVED")

        mock_email.assert_called_once_with("a@x.com")

        run = client.get(f"/agent/runs/{run_id}").json()
        self.assertEqual(run["status"], "COMPLETED")

        print("\nAPPROVAL TEST PASSED")

    @patch("approval_flow.send_email")
    def test_rejection_path(self, mock_email):

        response = client.post("/agent/run?to=a@x.com")
        data = response.json()

        action_id = data["action_id"]
        run_id = data["run_id"]

        self.assertEqual(data["status"], "PENDING")

        response = client.post(
            f"/pending-actions/{action_id}/reject"
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "REJECTED")

        mock_email.assert_not_called()

        run = client.get(f"/agent/runs/{run_id}").json()

        self.assertEqual(run["status"], "COMPLETED")
        self.assertEqual(
            run["response"],
            "Email not sent (rejected by reviewer)"
        )

        print("\nREJECTION TEST PASSED")


if __name__ == "__main__":
    unittest.main()
