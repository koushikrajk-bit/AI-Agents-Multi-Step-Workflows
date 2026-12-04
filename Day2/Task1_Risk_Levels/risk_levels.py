
# Week 6 - Day 2 - Task 1
# Risk Level Classification and Enforcement

tools = {
    "search_customer": "READ",
    "update_phone": "WRITE",
    "delete_customer": "DELETE_SEND",
    "send_email": "DELETE_SEND",
    "read_invoice": "READ",
    "create_ticket": "WRITE",
    "refund_payment": "DELETE_SEND",
    "export_report": "READ"
}


def execute_tool(tool_name, args=None, approved=False):

    if tool_name not in tools:
        return "Error: Tool not found"

    risk = tools[tool_name]

    print(f"Tool: {tool_name}")
    print(f"Risk: {risk}")

    # READ tools execute automatically
    if risk == "READ":
        print("READ tool executed automatically")
        return "SUCCESS: Read operation completed"

    # WRITE tools execute and notify
    elif risk == "WRITE":
        print("WRITE operation executed")
        print("Notification: Write operation performed")
        return "SUCCESS: Write operation completed"

    # DELETE_SEND tools require approval
    elif risk == "DELETE_SEND":

        if not approved:
            print("BLOCKED: Human approval required")
            return "PENDING: Approval required"

        print("Approval received")
        print("DELETE_SEND tool executed")
        return "SUCCESS: Approved operation completed"


if __name__ == "__main__":

    print("TOOL RISK CLASSIFICATION")
    print("-" * 40)

    for tool, risk in tools.items():
        print(f"{tool:20} : {risk}")

    print("\nTESTING TOOL EXECUTION")
    print("-" * 40)

    print(execute_tool("search_customer"))
    print()

    print(execute_tool("update_phone"))
    print()

    print(execute_tool("delete_customer"))
    print()

    print(execute_tool("send_email", approved=True))
