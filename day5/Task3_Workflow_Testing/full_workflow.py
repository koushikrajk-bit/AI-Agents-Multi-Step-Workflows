
import csv
import time
from pathlib import Path
from workflow_metrics import WorkflowMetrics


def run_workflow():
    metrics = WorkflowMetrics()
    metrics.start()

    prospects = [
        {"company": f"Company {i}", "contact": f"Contact {i}"}
        for i in range(1, 11)
    ]

    drafts_created = 0
    approvals = 0

    print("STARTING 10-PROSPECT WORKFLOW")

    for prospect in prospects:
        # Simulate research and email drafting.
        time.sleep(0.05)

        drafts_created += 1
        metrics.add_tokens(500)

        # Simulate approval of 8 drafts.
        if drafts_created <= 8:
            approvals += 1

        print(
            f"{prospect['company']}: "
            f"Draft created | "
            f"{'APPROVED' if drafts_created <= 8 else 'PENDING'}"
        )

    metrics.finish()

    report = metrics.report(len(prospects))

    print("\nWORKFLOW SUMMARY")
    print("-------------------------")
    print("Prospects processed:", len(prospects))
    print("Drafts created:", drafts_created)
    print("Approved drafts:", approvals)
    print("Pending drafts:", drafts_created - approvals)
    print("Execution time:", report["execution_time_seconds"], "seconds")
    print("Tokens used:", report["total_tokens"])
    print("Estimated cost: $", report["estimated_cost_usd"])


if __name__ == "__main__":
    run_workflow()
