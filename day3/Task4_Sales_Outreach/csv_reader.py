
import csv
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CSV_FILE = BASE_DIR / "prospects.csv"

REQUIRED_FIELDS = [
    "company",
    "contact_name",
    "email",
    "industry",
    "size"
]


def valid_email(email):
    pattern = r"^[\w.+-]+@[\w-]+\.[\w.-]+$"
    return re.match(pattern, email) is not None


def read_prospects():

    valid_prospects = []
    invalid_rows = []

    with open(CSV_FILE, "r", encoding="utf-8", newline="") as file:

        reader = csv.DictReader(file)

        for row_number, row in enumerate(reader, start=2):

            errors = []

            for field in REQUIRED_FIELDS:
                if not row.get(field, "").strip():
                    errors.append(f"Missing {field}")

            if row.get("email") and not valid_email(row["email"]):
                errors.append("Invalid email")

            if errors:
                invalid_rows.append({
                    "row": row_number,
                    "data": row,
                    "errors": errors
                })
            else:
                valid_prospects.append(row)

    print(f"Loaded {len(valid_prospects)} valid prospects")
    print(f"Invalid rows skipped: {len(invalid_rows)}")

    for item in invalid_rows:
        print(f"\nInvalid Row {item['row']}")
        print("Data:", item["data"])
        print("Errors:", item["errors"])

    return valid_prospects


if __name__ == "__main__":
    read_prospects()
