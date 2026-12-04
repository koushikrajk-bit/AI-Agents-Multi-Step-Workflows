
import sqlite3
import uuid
from datetime import datetime, timezone

from fastapi import FastAPI, HTTPException

app = FastAPI(title="Human Approval Workflow")

DB_NAME = "pending_actions.db"


# -----------------------------
# Database setup
# -----------------------------

def get_connection():
    return sqlite3.connect(DB_NAME)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pending_actions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            run_id TEXT,
            tool TEXT,
            args TEXT,
            status TEXT DEFAULT 'PENDING',
            created_at TEXT,
            result TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS agent_runs (
            run_id TEXT PRIMARY KEY,
            status TEXT,
            response TEXT
        )
    """)

    conn.commit()
    conn.close()


init_db()


# -----------------------------
# Tool execution
# -----------------------------

def send_email(to):
    print(f"EMAIL SENT TO: {to}")
    return f"Email successfully sent to {to}"


# -----------------------------
# Start agent task
# -----------------------------

def start_agent_task(to):

    run_id = str(uuid.uuid4())

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO agent_runs (run_id, status, response)
        VALUES (?, ?, ?)
    """, (run_id, "PAUSED", None))

    cursor.execute("""
        INSERT INTO pending_actions
        (run_id, tool, args, status, created_at)
        VALUES (?, ?, ?, ?, ?)
    """, (
        run_id,
        "send_email",
        to,
        "PENDING",
        datetime.now(timezone.utc).isoformat()
    ))

    action_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return {
        "run_id": run_id,
        "action_id": action_id,
        "tool": "send_email",
        "status": "PENDING",
        "message": "Waiting for human approval"
    }


# -----------------------------
# Get pending actions
# -----------------------------

@app.get("/pending-actions")
def get_pending_actions():

    conn = get_connection()
    conn.row_factory = sqlite3.Row

    actions = conn.execute("""
        SELECT * FROM pending_actions
        WHERE status = 'PENDING'
    """).fetchall()

    conn.close()

    return [dict(action) for action in actions]


# -----------------------------
# Approve action
# -----------------------------

@app.post("/pending-actions/{action_id}/approve")
def approve_action(action_id):

    conn = get_connection()
    cursor = conn.cursor()

    action = cursor.execute("""
        SELECT * FROM pending_actions WHERE id = ?
    """, (action_id,)).fetchone()

    if action is None:
        conn.close()
        raise HTTPException(404, "Action not found")

    if action[4] != "PENDING":
        conn.close()
        raise HTTPException(400, "Action already reviewed")

    # Execute only after approval
    result = send_email(action[3])

    cursor.execute("""
        UPDATE pending_actions
        SET status = 'APPROVED', result = ?
        WHERE id = ?
    """, (result, action_id))

    cursor.execute("""
        UPDATE agent_runs
        SET status = 'COMPLETED', response = ?
        WHERE run_id = ?
    """, (result, action[1]))

    conn.commit()
    conn.close()

    return {
        "status": "APPROVED",
        "result": result,
        "agent": "Run resumed and completed"
    }


# -----------------------------
# Reject action
# -----------------------------

@app.post("/pending-actions/{action_id}/reject")
def reject_action(action_id):

    conn = get_connection()
    cursor = conn.cursor()

    action = cursor.execute("""
        SELECT * FROM pending_actions WHERE id = ?
    """, (action_id,)).fetchone()

    if action is None:
        conn.close()
        raise HTTPException(404, "Action not found")

    if action[4] != "PENDING":
        conn.close()
        raise HTTPException(400, "Action already reviewed")

    result = "Email not sent (rejected by reviewer)"

    cursor.execute("""
        UPDATE pending_actions
        SET status = 'REJECTED', result = ?
        WHERE id = ?
    """, (result, action_id))

    cursor.execute("""
        UPDATE agent_runs
        SET status = 'COMPLETED', response = ?
        WHERE run_id = ?
    """, (result, action[1]))

    conn.commit()
    conn.close()

    return {
        "status": "REJECTED",
        "result": result,
        "agent": "Run resumed with rejection"
    }


# -----------------------------
# Start endpoint
# -----------------------------

@app.post("/agent/run")
def run_agent(to: str = "a@x.com"):
    return start_agent_task(to)


# -----------------------------
# Check agent run
# -----------------------------

@app.get("/agent/runs/{run_id}")
def get_agent_run(run_id):

    conn = get_connection()
    conn.row_factory = sqlite3.Row

    run = conn.execute("""
        SELECT * FROM agent_runs WHERE run_id = ?
    """, (run_id,)).fetchone()

    conn.close()

    if run is None:
        raise HTTPException(404, "Run not found")

    return dict(run)
