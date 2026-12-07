
# Mock Company Web Search Tool

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "company_data.json"


def search_company(name):

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        company_data = json.load(file)

    if name not in company_data:
        return {
            "error": f"No mock information found for {name}"
        }

    return company_data[name]


if __name__ == "__main__":

    result = search_company("Acme")

    print("Company Search Result:")
    print(result)
