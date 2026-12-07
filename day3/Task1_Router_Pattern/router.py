
# Task 1: Router Pattern

# Three specialist agents with their own system prompts and tools

agents = {
    "research": {
        "system_prompt": "You are a research agent. Find news and research information.",
        "tool": "mock_search_tool"
    },
    "writing": {
        "system_prompt": "You are a writing agent. Create emails and documents.",
        "tool": "email_writer_tool"
    },
    "data-lookup": {
        "system_prompt": "You are a data lookup agent. Find numbers and records.",
        "tool": "database_lookup_tool"
    }
}

# Fallback agent
fallback_agent = {
    "system_prompt": "Handle requests that do not match any specialist.",
    "tool": "general_help_tool"
}


# Router function
def router(request):

    text = request.lower()

    research_words = ["news", "research", "find information",
                      "search", "latest", "company updates"]

    writing_words = ["write", "email", "draft", "compose",
                     "reply", "follow-up", "letter"]

    data_words = ["how many", "count", "tickets", "salary",
                  "records", "database", "total", "number"]

    if any(word in text for word in research_words):
        return "research"

    elif any(word in text for word in writing_words):
        return "writing"

    elif any(word in text for word in data_words):
        return "data-lookup"

    return "fallback"


# Nine test requests: 3 per category
test_requests = [
    ("Find news about Acme", "research"),
    ("Research the latest AI trends", "research"),
    ("Search company updates", "research"),

    ("Write a follow-up email", "writing"),
    ("Draft a business proposal", "writing"),
    ("Compose a customer reply", "writing"),

    ("How many open tickets?", "data-lookup"),
    ("Count employee records", "data-lookup"),
    ("Find the total salary", "data-lookup")
]


# Test router and calculate accuracy
correct = 0

print("ROUTER PATTERN RESULTS")
print("-" * 50)

for request, expected in test_requests:

    selected = router(request)

    if selected == expected:
        correct += 1

    print(f"'{request}' -> {selected}")


accuracy = (correct / len(test_requests)) * 100

print("-" * 50)
print(f"Routing accuracy: {correct}/{len(test_requests)} ({accuracy:.0f}%)")


# Fallback test
print("\nFALLBACK TEST")
unknown_request = "Tell me a joke"
print(f"'{unknown_request}' -> {router(unknown_request)}")


# Display specialist agent information
print("\nSPECIALIST AGENTS")

for name, details in agents.items():
    print(f"\nAgent: {name}")
    print(f"System Prompt: {details['system_prompt']}")
    print(f"Tool: {details['tool']}")

print("\nFallback Agent:")
print(fallback_agent)
