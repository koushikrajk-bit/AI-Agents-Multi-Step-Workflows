
import sqlite3
import tempfile
import unittest
from pathlib import Path

from approval_service import send_approved_draft


class ApprovalEnforcementTests(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = str(Path(self.temp_dir.name) / "test.db")

        conn = sqlite3.connect(self.db_path)

        conn.executescript("""
            CREATE TABLE email_drafts (
                id INTEGER PRIMARY KEY,
                prospect_id INTEGER,
                company TEXT,
                contact_name TEXT,
                industry TEXT,
                subject TEXT,
                body TEXT,
                personalisation_points TEXT,
                status TEXT DEFAULT 'DRAFT',
                run_id TEXT
            );

            CREATE TABLE crm_activities (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                prospect_id INTEGER NOT NULL,
                email_subject TEXT NOT NULL,
                body TEXT NOT NULL,
                sent_at TEXT NOT NULL,
                run_id TEXT NOT NULL,
                UNIQUE(prospect_id, run_id)
            );

            INSERT INTO email_drafts
            VALUES
            (1, 101, 'Acme', 'John', 'Technology',
             'Business discussion', 'Hello John',
             'Cloud services', 'DRAFT', 'test_run'),

            (2, 102, 'Bright Solutions', 'Mary', 'Technology',
             'Partnership', 'Hello Mary',
             'Software solutions', 'APPROVED', 'test_run'),

            (3, 103, 'Green Energy', 'Alex', 'Energy',
             'Introduction', 'Hello Alex',
             'Renewable energy', 'APPROVED', 'test_run');
        """)

        conn.commit()
        conn.close()

        self.sent_drafts = []

    def fake_sender(self, draft):
        self.sent_drafts.append(draft["id"])

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_unapproved_draft_cannot_be_sent(self):
        result = send_approved_draft(
            self.db_path, 1, self.fake_sender
        )

        self.assertEqual(result["status"], "BLOCKED")
        self.assertEqual(len(self.sent_drafts), 0)

    def test_approved_draft_can_be_sent(self):
        result = send_approved_draft(
            self.db_path, 2, self.fake_sender
        )

        self.assertEqual(result["status"], "SENT")
        self.assertEqual(self.sent_drafts, [2])

    def test_restart_resume_does_not_send_duplicate(self):
        first = send_approved_draft(
            self.db_path, 2, self.fake_sender
        )

        # Simulate a restart by calling the service again.
        second = send_approved_draft(
            self.db_path, 2, self.fake_sender
        )

        self.assertEqual(first["status"], "SENT")
        self.assertEqual(second["status"], "ALREADY_SENT")
        self.assertEqual(self.sent_drafts.count(2), 1)

    def test_crm_unavailable_does_not_send_email(self):
        result = send_approved_draft(
            self.db_path,
            3,
            self.fake_sender,
            crm_available=False
        )

        self.assertEqual(result["status"], "CRM_UNAVAILABLE")
        self.assertEqual(len(self.sent_drafts), 0)

        conn = sqlite3.connect(self.db_path)
        status = conn.execute(
            "SELECT status FROM email_drafts WHERE id = 3"
        ).fetchone()[0]

        crm_count = conn.execute(
            "SELECT COUNT(*) FROM crm_activities WHERE prospect_id = 103"
        ).fetchone()[0]

        conn.close()

        self.assertEqual(status, "APPROVED")
        self.assertEqual(crm_count, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
