
import sqlite3
from pathlib import Path
from datetime import datetime
from flask import (
    Flask, render_template, request,
    redirect, url_for, flash
)

app = Flask(__name__)
app.secret_key = "day4-approval-workflow-key"

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR.parent / "Task1_Research" / "sales_outreach.db"


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def log_audit(conn, run_id, prospect_id, action, details):
    conn.execute(
        """
        INSERT INTO audit_trail
        (run_id, prospect_id, action, details, timestamp)
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            run_id,
            prospect_id,
            action,
            details,
            datetime.now().isoformat(timespec="seconds")
        )
    )


def create_approval_table():
    with get_db() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS approval_decisions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                draft_id INTEGER NOT NULL,
                reviewer TEXT NOT NULL,
                decision TEXT NOT NULL,
                reason TEXT,
                decided_at TEXT NOT NULL,
                run_id TEXT NOT NULL
            )
            """
        )


@app.route("/")
def index():
    with get_db() as conn:
        drafts = conn.execute(
            """
            SELECT
                d.*,
                r.research_notes AS research_summary
            FROM email_drafts d
            LEFT JOIN research r
                ON d.prospect_id = r.prospect_id
                AND d.run_id = r.run_id
            WHERE d.status = 'DRAFT'
            ORDER BY d.id
            """
        ).fetchall()

    return render_template("index.html", drafts=drafts)


@app.route("/approve/<int:draft_id>", methods=["POST"])
def approve(draft_id):
    reviewer = request.form.get("reviewer", "").strip() or "Reviewer"

    with get_db() as conn:
        draft = conn.execute(
            "SELECT * FROM email_drafts WHERE id = ?",
            (draft_id,)
        ).fetchone()

        if not draft or draft["status"] != "DRAFT":
            flash("This draft is no longer pending approval.")
            return redirect(url_for("index"))

        conn.execute(
            "UPDATE email_drafts SET status = 'APPROVED' WHERE id = ?",
            (draft_id,)
        )

        reason = "Approved without edits"

        conn.execute(
            """
            INSERT INTO approval_decisions
            (draft_id, reviewer, decision, reason, decided_at, run_id)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                draft_id, reviewer, "APPROVED", reason,
                datetime.now().isoformat(timespec="seconds"),
                draft["run_id"]
            )
        )

        log_audit(
            conn, draft["run_id"], draft["prospect_id"],
            "DRAFT_APPROVED", f"Draft {draft_id} approved by {reviewer}"
        )

    flash("Draft approved successfully. It has not been sent.")
    return redirect(url_for("index"))


@app.route("/reject/<int:draft_id>", methods=["POST"])
def reject(draft_id):
    reviewer = request.form.get("reviewer", "").strip() or "Reviewer"
    reason = request.form.get("reason", "").strip()

    if not reason:
        flash("Please provide a rejection reason.")
        return redirect(url_for("index"))

    with get_db() as conn:
        draft = conn.execute(
            "SELECT * FROM email_drafts WHERE id = ?",
            (draft_id,)
        ).fetchone()

        if not draft or draft["status"] != "DRAFT":
            flash("This draft is no longer pending review.")
            return redirect(url_for("index"))

        conn.execute(
            "UPDATE email_drafts SET status = 'REJECTED' WHERE id = ?",
            (draft_id,)
        )

        conn.execute(
            """
            INSERT INTO approval_decisions
            (draft_id, reviewer, decision, reason, decided_at, run_id)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                draft_id, reviewer, "REJECTED", reason,
                datetime.now().isoformat(timespec="seconds"),
                draft["run_id"]
            )
        )

        log_audit(
            conn, draft["run_id"], draft["prospect_id"],
            "DRAFT_REJECTED", f"Draft {draft_id} rejected: {reason}"
        )

    flash("Draft rejected. It will not be sent.")
    return redirect(url_for("index"))


@app.route("/edit/<int:draft_id>", methods=["GET", "POST"])
def edit(draft_id):
    with get_db() as conn:
        draft = conn.execute(
            "SELECT * FROM email_drafts WHERE id = ?",
            (draft_id,)
        ).fetchone()

        if not draft or draft["status"] != "DRAFT":
            flash("This draft is no longer available for editing.")
            return redirect(url_for("index"))

        if request.method == "POST":
            subject = request.form.get("subject", "").strip()
            body = request.form.get("body", "").strip()
            reviewer = request.form.get("reviewer", "").strip() or "Reviewer"
            reason = request.form.get("reason", "").strip()

            if not subject or not body:
                flash("Subject and body cannot be empty.")
                return render_template("edit.html", draft=draft)

            if not reason:
                reason = "Edited and approved"

            conn.execute(
                """
                UPDATE email_drafts
                SET subject = ?, body = ?, status = 'APPROVED'
                WHERE id = ?
                """,
                (subject, body, draft_id)
            )

            conn.execute(
                """
                INSERT INTO approval_decisions
                (draft_id, reviewer, decision, reason, decided_at, run_id)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    draft_id, reviewer, "EDITED_AND_APPROVED", reason,
                    datetime.now().isoformat(timespec="seconds"),
                    draft["run_id"]
                )
            )

            log_audit(
                conn, draft["run_id"], draft["prospect_id"],
                "DRAFT_EDITED_AND_APPROVED",
                f"Draft {draft_id} edited and approved by {reviewer}: {reason}"
            )

            flash("Edited draft approved successfully. It has not been sent.")
            return redirect(url_for("index"))

    return render_template("edit.html", draft=draft)


if __name__ == "__main__":
    create_approval_table()
    print("Approval UI starting...")
    print(f"Database: {DB_PATH}")
    app.run(debug=True)
