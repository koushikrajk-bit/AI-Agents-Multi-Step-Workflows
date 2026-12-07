from csv_reader import read_prospects
from tool_registry import execute_tool


def main():
    print("=" * 50)
    print("SALES OUTREACH AGENT")
    print("=" * 50)

    # Step 1: Load and validate prospects
    prospects = read_prospects()

    print("\nVALID PROSPECTS")
    print("-" * 50)

    for prospect in prospects:
        print(
            prospect["company"],
            "|",
            prospect["contact_name"],
            "|",
            prospect["email"]
        )

    # Step 2: Search company information
    print("\nMOCK COMPANY SEARCH")
    print("-" * 50)

    result = execute_tool("search_company", "Acme")

    print("\nSearch Result:")
    print(result)

    print("\nPROJECT COMPLETED SUCCESSFULLY")


if __name__ == "__main__":
    main()