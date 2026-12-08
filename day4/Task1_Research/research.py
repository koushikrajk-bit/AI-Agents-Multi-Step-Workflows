
import asyncio
import sqlite3
from datetime import datetime, timezone

RUN_ID = "run_2026_001"
DB_NAME = "sales_outreach.db"

# 10 sample prospects
prospects = [
    {"id": 1, "company": "Acme Technologies", "contact": "John", "industry": "Technology"},
    {"id": 2, "company": "Bright Solutions", "contact": "Sarah", "industry": "Software"},
    {"id": 3, "company": "Green Energy", "contact": "David", "industry": "Energy"},
    {"id": 4, "company": "HealthFirst", "contact": "Emma", "industry": "Healthcare"},
    {"id": 5, "company": "FinTech Pro", "contact": "Michael", "industry": "Finance"},
    {"id": 6, "company": "CloudWorks", "contact": "Olivia", "industry": "Cloud Computing"},
    {"id": 7, "company": "Smart Retail", "contact": "James", "industry": "Retail"},
    {"id": 8, "company": "EduTech Hub", "contact": "Sophia", "industry": "Education"},
    {"id": 9, "company": "AutoDrive", "contact": "Daniel", "industry": "Automotive"},
    {"id": 10, "company": "Unknown Company", "contact": "Alex", "industry": "Technology"}
]


# Create database tables
def setup_database():
    conn = sqlite3.connect(DB_NAME)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS research (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            prospect_id INTEGER,
            company TEXT,
            research_notes TEXT,
            research_status TEXT,
            run_id TEXT
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS audit_trail (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            run_id TEXT,
            prospect_id INTEGER,
            action TEXT,
            details TEXT,
            timestamp TEXT
        )
    """)

    conn.commit()
    conn.close()


# Log every workflow step
def audit_log(prospect_id, action, details):
    conn = sqlite3.connect(DB_NAME)

    conn.execute("""
        INSERT INTO audit_trail
        (run_id, prospect_id, action, details, timestamp)
        VALUES (?, ?, ?, ?, ?)
    """, (
        RUN_ID,
        prospect_id,
        action,
        details,
        datetime.now(timezone.utc).isoformat()
    ))

    conn.commit()
    conn.close()


# Mock web search
async def mock_web_search(company):
    await asyncio.sleep(1)

    if company == "Unknown Company":
        return None

    return {
        "news": f"{company} is expanding its business.",
        "products": f"{company} provides industry-related solutions.",
        "opportunity": "Potential interest in business automation."
    }


# Research one prospect
async def research_prospect(prospect, semaphore):
    async with semaphore:

        prospect_id = prospect["id"]
        company = prospect["company"]

        print(f"Researching: {company}")

        audit_log(prospect_id, "RESEARCH_STARTED", company)

        try:
            result = await mock_web_search(company)

            if result is None:
                notes = "No research available"
                status = "no research"

                print(f"No search result: {company}")

            else:
                notes = str(result)
                status = "researched"

                print(f"Research completed: {company}")

            conn = sqlite3.connect(DB_NAME)

            conn.execute("""
                INSERT INTO research
                (prospect_id, company, research_notes,
                 research_status, run_id)
                VALUES (?, ?, ?, ?, ?)
            """, (
                prospect_id,
                company,
                notes,
                status,
                RUN_ID
            ))

            conn.commit()
            conn.close()

            audit_log(
                prospect_id,
                "RESEARCH_SAVED",
                status
            )

        except Exception as error:
            audit_log(
                prospect_id,
                "RESEARCH_ERROR",
                str(error)
            )

            print(f"Error researching {company}: {error}")


# Main workflow
async def main():

    setup_database()

    audit_log(None, "RUN_STARTED", RUN_ID)

    semaphore = asyncio.Semaphore(3)

    tasks = [
        research_prospect(prospect, semaphore)
        for prospect in prospects
    ]

    await asyncio.gather(*tasks)

    conn = sqlite3.connect(DB_NAME)

    researched = conn.execute("""
        SELECT COUNT(*)
        FROM research
        WHERE run_id = ? AND research_status = 'researched'
    """, (RUN_ID,)).fetchone()[0]

    no_research = conn.execute("""
        SELECT COUNT(*)
        FROM research
        WHERE run_id = ? AND research_status = 'no research'
    """, (RUN_ID,)).fetchone()[0]

    conn.close()

    audit_log(
        None,
        "RUN_COMPLETED",
        f"Researched {researched}, no research {no_research}"
    )

    print("\n========== FINAL RESULTS ==========")
    print(f"Run ID: {RUN_ID}")
    print(f"Researched: {researched}/10")
    print(f"No research: {no_research}")
    print("===================================")


if __name__ == "__main__":
    asyncio.run(main())
