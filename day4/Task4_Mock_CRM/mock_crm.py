
import sqlite3
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR.parent / "Task1_Research" / "sales_outreach.db"

RUN_ID = "run_2026_001"

# We will test exactly three approved drafts.
MAX_EMAILS_PER_RUN = 3

SENT_DIR = BASE_DIR / "sent_emails"
SENT_DIR.mkdir(exist_ok=True)


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def create_crm_table():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS crm_activities (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                prospect_id INTEGER NOT NULL,
                email_subject TEXT NOT NULL,
                body TEXT NOT NULL,
                sent_at TEXT NOT NULL,
                run_id TEXT NOT NULL,
                UNIQUE(prospect_id, run_id)
            )
        """)

    print("CRM activities table ready.")


def log_audit(conn, prospect_id, action, details):
    conn.execute("""
        INSERT INTO audit_trail
        (run_id, prospect_id, action, details, timestamp)
        VALUES (?, ?, ?, ?, ?)
    """, (
        RUN_ID,
        prospect_id,
        action,
        details,
        datetime.now().isoformat(timespec="seconds")
    ))


def send_mock_email(draft):
    filename = SENT_DIR / f"prospect_{draft['prospect_id']}.txt"

    content = f"""
MOCK EMAIL SENT
================================
Company: {draft['company']}
Contact: {draft['contact_name']}
Subject: {draft['subject']}

{draft['body']}

Run ID: {draft['run_id']}
================================
"""

    filename.write_text(content, encoding="utf-8")

    print(f"Mock email saved: {filename.name}")


def process_approved_emails():
    with get_db() as conn:
        # Select the first three approved/sent drafts for this test.
        # Including SENT prevents a repeat run from selecting draft 4.
        drafts = conn.execute("""
            SELECT *
            FROM email_drafts
            WHERE run_id = ?
              AND status IN ('APPROVED', 'SENT')
            ORDER BY id
            LIMIT ?
        """, (RUN_ID, MAX_EMAILS_PER_RUN)).fetchall()

    sent_count = 0
    skipped_count = 0

    for draft in drafts:

        # Only APPROVED drafts can be sent.
        if draft["status"] != "APPROVED":
            print(
                f"Skipping {draft['company']}: "
                f"already processed (status={draft['status']})."
            )
            skipped_count += 1
            continue

        sent_at = datetime.now().isoformat(timespec="seconds")

        with get_db() as conn:
            # Recheck the status immediately before processing.
            current = conn.execute("""
                SELECT status
                FROM email_drafts
                WHERE id = ?
            """, (draft["id"],)).fetchone()

            if not current or current["status"] != "APPROVED":
                print(f"Skipping draft {draft['id']}: not approved.")
                skipped_count += 1
                continue

            # Check CRM for an existing activity.
            existing = conn.execute("""
                SELECT id
                FROM crm_activities
                WHERE prospect_id = ? AND run_id = ?
            """, (draft["prospect_id"], RUN_ID)).fetchone()

            if existing:
                print(f"Skipping duplicate CRM activity for {draft['company']}.")
                skipped_count += 1
                continue

            # Simulate sending by saving the email to a text file.
            send_mock_email(draft)

            # Save the CRM activity.
            conn.execute("""
                INSERT INTO crm_activities
                (prospect_id, email_subject, body, sent_at, run_id)
                VALUES (?, ?, ?, ?, ?)
            """, (
                draft["prospect_id"],
                draft["subject"],
                draft["body"],
                sent_at,
                RUN_ID
            ))

            # Mark as SENT only after CRM logging.
            conn.execute("""
                UPDATE email_drafts
                SET status = 'SENT'
                WHERE id = ?
            """, (draft["id"],))

            log_audit(
                conn,
                draft["prospect_id"],
                "MOCK_EMAIL_SENT",
                f"Mock email sent for draft {draft['id']}"
            )

            log_audit(
                conn,
                draft["prospect_id"],
                "CRM_ACTIVITY_LOGGED",
                f"CRM activity created for draft {draft['id']}"
            )

            sent_count += 1
            print(f"Email sent and CRM logged: {draft['company']}")

    print("\n========== CRM PROCESSING RESULTS ==========")
    print(f"Run ID: {RUN_ID}")
    print(f"Emails sent and logged: {sent_count}")
    print(f"Skipped: {skipped_count}")
    print("============================================")


def verify_results():
    with get_db() as conn:
        activities = conn.execute("""
            SELECT prospect_id, email_subject, sent_at, run_id
            FROM crm_activities
            WHERE run_id = ?
            ORDER BY id
        """, (RUN_ID,)).fetchall()

        rejected = conn.execute("""
            SELECT COUNT(*)
            FROM email_drafts
            WHERE run_id = ? AND status = 'REJECTED'
        """, (RUN_ID,)).fetchone()[0]

        sent = conn.execute("""
            SELECT COUNT(*)
            FROM email_drafts
            WHERE run_id = ? AND status = 'SENT'
        """, (RUN_ID,)).fetchone()[0]

        print("\n========== CRM DATABASE VERIFICATION ==========")
        print(f"CRM activity records: {len(activities)}")
        print(f"Drafts marked SENT: {sent}")
        print(f"Rejected drafts: {rejected}")

        for activity in activities:
            print(dict(activity))

        print("===============================================")


if __name__ == "__main__":
    print("Starting Mock CRM Integration...")
    create_crm_table()
    process_approved_emails()
    verify_results()
