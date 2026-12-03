
# Week 6 - Day 1
# Task 2: Agent Loop and Stopping Conditions

MAX_ITERATIONS = 8


# Mock LLM
def llm(messages):
    task = messages[0]

    if "Zoho" in task:
        if len(messages) == 1:
            return {
                "thought": "I need to find Zoho's employee count.",
                "action": "search_company",
                "args": {"name": "Zoho"}
            }

        if len(messages) == 2:
            return {
                "thought": "Now I will calculate 15% of employees.",
                "action": "calculate",
                "args": {"expression": "18000*0.15"}
            }

        return {
            "final": "15% of Zoho's employees is 2700."
        }

    return {
        "thought": "I need more information to complete this task.",
        "action": "get_weather",
        "args": {"city": "Unknown"}
    }


# Mock tools
def search_company(name):
    return {"employees": 18000}


def calculate(expression):
    return eval(expression, {"__builtins__": {}}, {})


def get_weather(city):
    return "Weather information unavailable"


# Tool registry
tools = {
    "search_company": search_company,
    "calculate": calculate,
    "get_weather": get_weather
}


# Agent loop
def run_agent(task):

    messages = [task]
    iterations = 0

    while iterations < MAX_ITERATIONS:

        iterations += 1

        response = llm(messages)

        if "final" in response:
            print("\nFinal answer:", response["final"])
            return

        print(f"\nStep {iterations}")
        print("Thought:", response["thought"])

        action = response["action"]
        args = response["args"]

        print("Action:", action, args)

        if action not in tools:
            observation = "Error: unknown tool"
        else:
            observation = tools[action](**args)

        print("Observation:", observation)

        messages.append(observation)

        if isinstance(observation, dict) and "employees" in observation:
            messages.append("Company employee count found: 18000")

    print("\nStopped: Maximum iterations reached.")


# Test 1
print("========== TEST 1: COMPLETE TASK ==========")

run_agent(
    "Find the size of company Zoho and calculate 15% of its employee count"
)


# Test 2
print("\n========== TEST 2: UNFINISHED TASK ==========")

run_agent("Complete a task that cannot be finished")
