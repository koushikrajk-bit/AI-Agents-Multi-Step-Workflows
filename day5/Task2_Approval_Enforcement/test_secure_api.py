
import sqlite3
import tempfile
import unittest
from pathlib import Path

from secure_api import create_app


class SecureAPITests(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = str(Path(self.temp_dir.name) / "api_test.db")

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
                status TEXT,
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
            VALUES (
                1, 101, 'Acme', 'John', 'Technology',
                'Introduction', 'Hello John',
                'Cloud services', 'DRAFT', 'api_test'
            );
        """)

        conn.commit()
        conn.close()

        self.sent = []

        def fake_sender(draft):
            self.sent.append(draft["id"])

        self.app = create_app(self.db_path, fake_sender)
        self.client = self.app.test_client()

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_direct_send_bypass_returns_403(self):
        response = self.client.post("/api/send/1")

        self.assertEqual(response.status_code, 403)
        self.assertEqual(response.json["status"], "BLOCKED")
        self.assertEqual(len(self.sent), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
