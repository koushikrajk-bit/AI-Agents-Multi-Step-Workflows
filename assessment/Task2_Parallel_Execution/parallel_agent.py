
import asyncio
import random
import time

# --------------------------------
# MOCK ASYNC TOOLS
# --------------------------------

async def get_order(order_id):
    await asyncio.sleep(1)
    return {
        "order_id": order_id,
        "amount": 2500,
        "status": "Delivered"
    }


async def get_customer(customer_id):
    await asyncio.sleep(1)
    return {
        "customer_id": customer_id,
        "name": "John Smith"
    }


async def check_policy(order_id):
    await asyncio.sleep(1)
    return "eligible"


# --------------------------------
# TOOL WITH RANDOM FAILURE
# --------------------------------

async def unreliable_tool():
    await asyncio.sleep(0.2)

    if random.random() < 0.5:
        raise TimeoutError("timeout")

    return "succeeded"


# --------------------------------
# LIMITED RETRY
# --------------------------------

async def call_with_retry(max_retries=2):

    for attempt in range(max_retries + 1):

        try:
            result = await unreliable_tool()
            return result

        except TimeoutError as error:

            print(f"Tool failed: {error}")

            if attempt < max_retries:
                print(f"Retry {attempt + 1}")
            else:
                return "Tool failed after maximum retries"


# --------------------------------
# SEQUENTIAL EXECUTION
# --------------------------------

async def sequential_execution():

    start = time.perf_counter()

    order = await get_order("1042")
    customer = await get_customer("5")
    policy = await check_policy("1042")

    elapsed = time.perf_counter() - start

    return elapsed, order, customer, policy


# --------------------------------
# PARALLEL EXECUTION
# --------------------------------

async def parallel_execution():

    start = time.perf_counter()

    order, customer, policy = await asyncio.gather(
        get_order("1042"),
        get_customer("5"),
        check_policy("1042")
    )

    elapsed = time.perf_counter() - start

    return elapsed, order, customer, policy


# --------------------------------
# MAIN AGENT
# --------------------------------

async def main():

    print("=" * 50)
    print("TASK 2: PARALLEL EXECUTION")
    print("=" * 50)

    # Sequential test
    seq_time, _, _, _ = await sequential_execution()

    # Parallel test
    par_time, order, customer, policy = await parallel_execution()

    print(f"\nSequential: {seq_time:.1f} s")
    print(f"Parallel:   {par_time:.1f} s")

    saved = seq_time - par_time

    print(f"Time saved: {saved:.1f} s")

    print("\nParallel Tool Results:")
    print("Order:", order)
    print("Customer:", customer)
    print("Policy:", policy)

    # --------------------------------
    # THREE ERROR RECOVERY RUNS
    # --------------------------------

    print("\n" + "=" * 50)
    print("ERROR RECOVERY TEST - 3 RUNS")
    print("=" * 50)

    for run in range(1, 4):

        print(f"\nRun {run}:")

        result = await call_with_retry(max_retries=2)

        print("Final result:", result)

        print("Agent completed without crashing.")


if __name__ == "__main__":
    asyncio.run(main())
