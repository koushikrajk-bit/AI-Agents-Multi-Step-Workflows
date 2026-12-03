
# Week 6 - Day 1
# Task 1: Tool Registry

def search_company(name):
    return {"company": name, "employees": 18000}


def get_weather(city):
    return {"city": city, "weather": "Sunny", "temperature": 30}


def calculate(expression):
    import ast
    import operator

    operations = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv
    }

    def solve(node):
        if isinstance(node, ast.Expression):
            return solve(node.body)
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in operations:
            return operations[type(node.op)](
                solve(node.left), solve(node.right)
            )
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            return -solve(node.operand)
        raise ValueError("Invalid expression")

    try:
        return solve(ast.parse(expression, mode="eval"))
    except Exception:
        return "Error: Invalid expression"


def send_email(to, body):
    return f"Mock email sent to {to}: {body}"


# Tool Registry
tools = {
    "search_company": {
        "fn": search_company,
        "schema": {"name": "string"},
        "requires_approval": False
    },
    "get_weather": {
        "fn": get_weather,
        "schema": {"city": "string"},
        "requires_approval": False
    },
    "calculate": {
        "fn": calculate,
        "schema": {"expression": "string"},
        "requires_approval": False
    },
    "send_email": {
        "fn": send_email,
        "schema": {"to": "string", "body": "string"},
        "requires_approval": True
    }
}


# Generate schemas for LLM
def get_tool_schemas():
    schemas = []

    for name, tool in tools.items():
        schemas.append({
            "name": name,
            "parameters": tool["schema"],
            "requires_approval": tool["requires_approval"]
        })

    return schemas


# Execute registered tools
def execute_tool(name, args):

    if name not in tools:
        return "Error: unknown tool"

    for parameter in tools[name]["schema"]:
        if parameter not in args:
            return f"Error: missing argument '{parameter}'"

    if tools[name]["requires_approval"]:
        return "Approval required before executing this tool"

    try:
        return tools[name]["fn"](**args)
    except Exception as error:
        return f"Error: {error}"


# Display results
print("Registered tools:")

for name, tool in tools.items():
    approval = " (approval required)" if tool["requires_approval"] else ""
    print(name + approval)

print("\nTool schemas:")
print(get_tool_schemas())

print("\nTool execution results:")

print("Company:", execute_tool("search_company", {"name": "Zoho"}))
print("Weather:", execute_tool("get_weather", {"city": "Chennai"}))
print("Calculation:", execute_tool("calculate", {"expression": "100+50"}))
print("Email:", execute_tool("send_email", {
    "to": "test@example.com",
    "body": "Hello"
}))

print("Unknown tool:", execute_tool("delete_all", {}))
print("Missing argument:", execute_tool("search_company", {}))
