
import sqlite3
import json
import ast
from pydantic import BaseModel, Field

DB_PATH = "../Task1_Research/sales_outreach.db"
RUN_ID = "run_2026_001"

COMPANY_PITCH = (
    "Our team helps businesses streamline workflows "
    "and improve operational efficiency."
)

# Prospect contact information
CONTACTS = {
    1: ("John", "Technology"),
    2: ("Sarah", "Software"),
    3: ("David", "Energy"),
    4: ("Emma", "Healthcare"),
    5: ("Michael", "Finance"),
    6: ("Olivia", "Cloud Computing"),
    7: ("James", "Retail"),
    8: ("Sophia", "Education"),
    9: ("Daniel", "Automotive"),
    10: ("Alex", "Technology")
}


# Pydantic structured output
class EmailDraft(BaseModel):
    subject: str = Field(min_length=5)
    body: str = Field(min_length=20)
    personalisation_points: list[str]


# Read research records
def get_research():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    rows = conn.execute("""
        SELECT prospect_id, company, research_notes,
               research_status
        FROM research
        WHERE run_id = ?
        ORDER BY prospect_id
    """, (RUN_ID,)).fetchall()

    conn.close()
    return rows


# Generate personalised email
def generate_email(row):

    prospect_id = row["prospect_id"]
    company = row["company"]

    contact, industry = CONTACTS[prospect_id]

    if row["research_status"] == "researched":

        notes = ast.literal_eval(row["research_notes"])

        news = notes["news"]
        products = notes["products"]
        opportunity = notes["opportunity"]

        personalisation_points = [
            news,
            products,
            opportunity
        ]

        body = f"""Hi {contact},

I came across this update: {news}

I also noticed that {products}

This could be relevant because {opportunity}

{COMPANY_PITCH}

Would you be available for a short conversation
to explore whether we could help?

Best regards,
Sales Team"""

    else:

        personalisation_points = [
            "No research result was available."
        ]

        body = f"""Hi {contact},

I wanted to introduce our team and explore
whether there may be an opportunity to connect
with your organization in the {industry} industry.

{COMPANY_PITCH}

Would you be available for a short conversation?

Best regards,
Sales Team"""

    subject = f"Exploring opportunities with {company}"

    return EmailDraft(
        subject=subject,
        body=body,
        personalisation_points=personalisation_points
    )


# Grounding guardrail
def check_grounding(draft, row):

    if row["research_status"] == "no research":

        # Do not allow unsupported company-specific claims
        forbidden_claims = [
            "is expanding its business",
            "provides industry-related solutions",
            "Potential interest in business automation"
        ]

        return not any(
            claim in draft.body
            for claim in forbidden_claims
        )

    notes = ast.literal_eval(row["research_notes"])

    for point in draft.personalisation_points:

        if point not in notes.values():
            return False

        if point not in draft.body:
            return False

    return True


# Create email drafts table
def setup_database(conn):

    conn.execute("""
        CREATE TABLE IF NOT EXISTS email_drafts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            prospect_id INTEGER,
            company TEXT,
            contact_name TEXT,
            industry TEXT,
            subject TEXT,
            body TEXT,
            personalisation_points TEXT,
            status TEXT DEFAULT 'DRAFT',
            run_id TEXT,
            UNIQUE(prospect_id, run_id)
        )
    """)

    conn.commit()


# Save draft
def save_draft(conn, row, draft):

    contact, industry = CONTACTS[row["prospect_id"]]

    conn.execute("""
        INSERT INTO email_drafts (
            prospect_id,
            company,
            contact_name,
            industry,
            subject,
            body,
            personalisation_points,
            status,
            run_id
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, 'DRAFT', ?)

        ON CONFLICT(prospect_id, run_id)
        DO UPDATE SET
            subject = excluded.subject,
            body = excluded.body,
            personalisation_points = excluded.personalisation_points
        WHERE email_drafts.status = 'DRAFT'
    """, (
        row["prospect_id"],
        row["company"],
        contact,
        industry,
        draft.subject,
        draft.body,
        json.dumps(draft.personalisation_points),
        RUN_ID
    ))


# Main workflow
def main():

    rows = get_research()

    conn = sqlite3.connect(DB_PATH)

    setup_database(conn)

    print("\n========== EMAIL DRAFT GENERATION ==========\n")

    successful = 0

    for row in rows:

        try:

            # Generate structured email
            draft = generate_email(row)

            # Validate Pydantic output
            validated_draft = EmailDraft.model_validate(
                draft.model_dump()
            )

            # Check grounding
            if not check_grounding(validated_draft, row):
                print(f"GUARDRAIL FAILED: {row['company']}")
                continue

            # Save email
            save_draft(conn, row, validated_draft)

            successful += 1

            print(f"Draft created: {row['company']}")
            print(f"Subject: {validated_draft.subject}")
            print("Pydantic validation: PASSED")
            print("Grounding check: PASSED")
            print("Status: DRAFT")
            print("-" * 45)

        except Exception as error:

            print(f"Error for {row['company']}: {error}")

    conn.commit()

    total = conn.execute("""
        SELECT COUNT(*)
        FROM email_drafts
        WHERE run_id = ?
    """, (RUN_ID,)).fetchone()[0]

    print("\n========== FINAL RESULTS ==========")
    print(f"Run ID: {RUN_ID}")
    print(f"Processed drafts: {successful}")
    print(f"Total saved drafts: {total}")
    print("Status: DRAFT")
    print("===================================")

    conn.close()


if __name__ == "__main__":
    main()
