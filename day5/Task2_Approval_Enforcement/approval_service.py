
import sqlite3
from datetime import datetime


def send_approved_draft(db_path, draft_id, sender, crm_available=True):
    """
    Send only approved drafts.
    Check CRM availability and existing CRM records before sending.
    """

    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row

    try:
        draft = conn.execute(
            "SELECT * FROM email_drafts WHERE id = ?",
            (draft_id,)
        ).fetchone()

        if draft is None:
            return {"status": "NOT_FOUND", "message": "Draft not found."}

        if draft["status"] == "SENT":
            return {
                "status": "ALREADY_SENT",
                "message": "This draft was already sent."
            }

        if draft["status"] != "APPROVED":
            return {
                "status": "BLOCKED",
                "message": "Approval is required before sending."
            }

        # Do not send if CRM is unavailable.
        if not crm_available:
            return {
                "status": "CRM_UNAVAILABLE",
                "message": "CRM is unavailable. Email was not sent."
            }

        # Check whether this email was already logged.
        existing = conn.execute(
            """
            SELECT id FROM crm_activities
            WHERE prospect_id = ? AND run_id = ?
            """,
            (draft["prospect_id"], draft["run_id"])
        ).fetchone()

        if existing:
            conn.execute(
                "UPDATE email_drafts SET status = 'SENT' WHERE id = ?",
                (draft_id,)
            )
            conn.commit()

            return {
                "status": "ALREADY_LOGGED",
                "message": "Existing CRM record found. No duplicate email sent."
            }

        # Call the sender only after approval and CRM checks.
        sender(draft)

        conn.execute(
            """
            INSERT INTO crm_activities
            (prospect_id, email_subject, body, sent_at, run_id)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                draft["prospect_id"],
                draft["subject"],
                draft["body"],
                datetime.now().isoformat(),
                draft["run_id"]
            )
        )

        conn.execute(
            "UPDATE email_drafts SET status = 'SENT' WHERE id = ?",
            (draft_id,)
        )

        conn.commit()

        return {
            "status": "SENT",
            "message": "Email sent and CRM activity logged."
        }

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()
