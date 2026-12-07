
# Task 3: Parallel Sub-Agents and Aggregation

import asyncio
import time
import json
from pathlib import Path


# Audit log file
BASE_DIR = Path(__file__).resolve().parent
AUDIT_FILE = BASE_DIR / "audit_log.json"


# Save every agent output in audit log
audit_log = []


async def company_news_agent():
    print("[News Agent] Searching company news...")
    await asyncio.sleep(3)

    result = {
        "agent": "company_news",
        "status": "success",
        "output": "Acme is expanding its AI business."
    }

    audit_log.append(result)
    return result


async def products_agent():
    print("[Products Agent] Searching products...")
    await asyncio.sleep(3)

    result = {
        "agent": "products",
        "status": "success",
        "output": "Acme provides cloud software and AI solutions."
    }

    audit_log.append(result)
    return result


async def leadership_agent():
    print("[Leadership Agent] Searching leadership...")
    await asyncio.sleep(3)

    result = {
        "agent": "leadership",
        "status": "success",
        "output": "Acme leadership focuses on digital transformation."
    }

    audit_log.append(result)
    return result


# Sequential execution
async def run_sequential():
    start = time.perf_counter()

    results = []

    results.append(await company_news_agent())
    results.append(await products_agent())
    results.append(await leadership_agent())

    total_time = time.perf_counter() - start

    return results, total_time


# Parallel execution with failure handling
async def safe_agent(agent_function, agent_name):

    try:
        return await agent_function()

    except Exception as error:
        result = {
            "agent": agent_name,
            "status": "failed",
            "output": str(error)
        }

        audit_log.append(result)
        return result


async def run_parallel():

    start = time.perf_counter()

    results = await asyncio.gather(
        safe_agent(company_news_agent, "company_news"),
        safe_agent(products_agent, "products"),
        safe_agent(leadership_agent, "leadership")
    )

    total_time = time.perf_counter() - start

    return results, total_time


# Simulate an agent failure for testing
async def failing_news_agent():

    print("[News Agent] Simulating failure...")
    await asyncio.sleep(3)

    raise Exception("Company news service unavailable")


async def run_with_failure():

    print("\nTESTING PARTIAL FAILURE")

    results = await asyncio.gather(
        safe_agent(failing_news_agent, "company_news"),
        safe_agent(products_agent, "products"),
        safe_agent(leadership_agent, "leadership")
    )

    return results


# Mock final LLM aggregation
def aggregate_results(results):

    print("\n[Aggregator] Creating final summary...")

    successful = [
        item for item in results
        if item["status"] == "success"
    ]

    failed = [
        item for item in results
        if item["status"] == "failed"
    ]

    summary = "COMPANY SUMMARY\n"

    for item in successful:
        summary += f"\n{item['agent']}: {item['output']}"

    if failed:
        summary += "\n\nMissing information:"
        for item in failed:
            summary += f"\n{item['agent']}: {item['output']}"

    print(summary)

    print(
        f"\nSummary produced with "
        f"{len(successful)}/3 sources"
    )


# Main function
async def main():

    print("=" * 50)
    print("SEQUENTIAL EXECUTION")
    print("=" * 50)

    sequential_results, sequential_time = await run_sequential()

    print("\n" + "=" * 50)
    print("PARALLEL EXECUTION")
    print("=" * 50)

    parallel_results, parallel_time = await run_parallel()

    print("\n" + "=" * 50)
    print("EXECUTION TIME COMPARISON")
    print("=" * 50)

    print(f"Sequential: {sequential_time:.2f} seconds")
    print(f"Parallel: {parallel_time:.2f} seconds")

    aggregate_results(parallel_results)

    # Test failure handling
    failure_results = await run_with_failure()

    print("\nFAILURE HANDLING SUMMARY")
    aggregate_results(failure_results)

    # Save audit log
    with open(AUDIT_FILE, "w", encoding="utf-8") as file:
        json.dump(audit_log, file, indent=4)

    print(f"\nAudit log saved: {AUDIT_FILE.name}")
    print(f"Total audit entries: {len(audit_log)}")


if __name__ == "__main__":
    asyncio.run(main())
