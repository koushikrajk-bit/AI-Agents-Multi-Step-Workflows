from mock_search import search_company

tool_registry = {
    "search_company": {
        "function": search_company,
        "risk_level": "READ",
        "description": "Search mock company news, products and pain points."
    }
}


def execute_tool(tool_name, *args):
    if tool_name not in tool_registry:
        raise ValueError(f"Tool not registered: {tool_name}")

    tool = tool_registry[tool_name]

    print(f"Executing tool: {tool_name}")
    print(f"Risk Level: {tool['risk_level']}")

    return tool["function"](*args)


if __name__ == "__main__":
    result = execute_tool("search_company", "Acme")

    print("\nTool Output:")
    print(result)