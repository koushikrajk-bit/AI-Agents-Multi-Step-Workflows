
# Week 6 - Day 1
# Task 3: Parallel Execution and Error Recovery

import asyncio
import time
import random


# Three mock async tools
async def tool1():
    await asyncio.sleep(1)
    return "Tool 1 completed successfully"


async def tool2():
    await asyncio.sleep(1)

    if random.random() < 0.5:
        raise Exception("timeout")

    return "Tool 2 completed successfully"


async def tool3():
    await asyncio.sleep(1)
    return "Tool 3 completed successfully"


# Sequential execution
async def sequential_execution():
    start = time.time()

    await tool1()

    try:
        await tool2()
    except Exception:
        pass

    await tool3()

    return time.time() - start


# Parallel execution with error recovery
async def parallel_execution():
    start = time.time()

    results = await asyncio.gather(
        tool1(),
        tool2(),
        tool3(),
        return_exceptions=True
    )

    elapsed = time.time() - start

    print("\nParallel execution results:")

    for i, result in enumerate(results, 1):

        if isinstance(result, Exception):
            print(f"Tool {i} failed: {result}")
            print("Observation sent to LLM")

            # Maximum 2 retries
            for retry in range(1, 3):
                try:
                    print(f"Retry {retry}")
                    if i == 2:
                        result = await tool2()
                    elif i == 1:
                        result = await tool1()
                    else:
                        result = await tool3()

                    print(f"Tool {i} succeeded:", result)
                    break

                except Exception as error:
                    print(f"Retry {retry} failed:", error)

            else:
                print(f"Tool {i} stopped after 2 retries")

        else:
            print(result)

    return elapsed


# Main program
async def main():

    print("========== SEQUENTIAL EXECUTION ==========")

    sequential_time = await sequential_execution()

    print(f"Sequential: {sequential_time:.1f} s")

    print("\n========== PARALLEL EXECUTION ==========")

    parallel_time = await parallel_execution()

    print(f"Parallel: {parallel_time:.1f} s")


asyncio.run(main())
