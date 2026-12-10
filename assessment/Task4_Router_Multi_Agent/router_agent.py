
import asyncio

# --------------------------------
# SPECIALIST AGENTS
# --------------------------------

def refund_agent(request):
    return "Refund Agent: Handling refund request."


def order_status_agent(request):
    return "Order Status Agent: Checking order details."


def general_info_agent(request):
    return "General Info Agent: Providing general information."


# --------------------------------
# ROUTER
# --------------------------------


def router(request):

    text = request.lower()

    # Refund specialist
    refund_keywords = [
        "refund",
        "money back",
        "return my money",
        "reimbursement",
        "return money"
    ]

    # Order status specialist
    order_keywords = [
        "order status",
        "track order",
        "track my order",
        "delivery",
        "where is my order"
    ]

    if any(word in text for word in refund_keywords):
        return "refund"

    elif any(word in text for word in order_keywords):
        return "order-status"

    else:
        return "general-info"



# --------------------------------
# ROUTE REQUEST
# --------------------------------

def process_request(request):

    selected_agent = router(request)

    if selected_agent == "refund":
        response = refund_agent(request)

    elif selected_agent == "order-status":
        response = order_status_agent(request)

    else:
        response = general_info_agent(request)

    return selected_agent, response


# --------------------------------
# TEST 9 REQUESTS
# --------------------------------

def test_router():

    test_cases = [
        ("I want a refund", "refund"),
        ("Please return my money", "refund"),
        ("I need reimbursement", "refund"),

        ("Check my order status", "order-status"),
        ("Track my order", "order-status"),
        ("Where is my delivery?", "order-status"),

        ("Tell me about your services", "general-info"),
        ("What are your business hours?", "general-info"),
        ("How can I contact support?", "general-info")
    ]

    correct = 0

    print("\nROUTER TEST RESULTS")
    print("=" * 50)

    for request, expected in test_cases:

        actual, response = process_request(request)

        if actual == expected:
            correct += 1
            result = "PASS"
        else:
            result = "FAIL"

        print("\nRequest:", request)
        print("Expected:", expected)
        print("Actual:", actual)
        print("Result:", result)

    accuracy = (correct / len(test_cases)) * 100

    print("\nTotal Tests:", len(test_cases))
    print("Correct Routes:", correct)
    print(f"Routing Accuracy: {correct}/{len(test_cases)}")
    print(f"Accuracy Percentage: {accuracy:.2f}%")


# --------------------------------
# PARALLEL SUB-AGENTS
# --------------------------------

async def research_order():

    await asyncio.sleep(1)

    return "Order Agent: Order 1042 is delivered."


async def research_customer():

    await asyncio.sleep(1)

    return "Customer Agent: Customer 5 is registered."


async def orchestrator():

    print("\nORCHESTRATOR: Starting parallel agents")

    order_result, customer_result = await asyncio.gather(
        research_order(),
        research_customer()
    )

    print("\nPARALLEL SUB-AGENT RESULTS")

    print(order_result)
    print(customer_result)

    final_answer = (
        "Final Answer: Order 1042 is delivered. "
        "Customer 5 is registered."
    )

    print("\nAGGREGATED RESULT")
    print(final_answer)


# --------------------------------
# MAIN
# --------------------------------

async def main():

    print("=" * 50)
    print("TASK 4: ROUTER AND MULTI-AGENT SYSTEM")
    print("=" * 50)

    test_router()

    await orchestrator()


if __name__ == "__main__":

    asyncio.run(main())
