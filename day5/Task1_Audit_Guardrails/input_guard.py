
import csv
from pathlib import Path


REQUIRED_COLUMNS = {
    "company",
    "contact_name",
    "business_email"
}


def validate_csv(file_path):
    path = Path(file_path)

    # Check file extension
    if path.suffix.lower() != ".csv":
        return False, "Only CSV files are allowed."

    # Check file existence
    if not path.exists() or not path.is_file():
        return False, "File does not exist."

    # Check empty file
    if path.stat().st_size == 0:
        return False, "CSV file is empty."

    try:
        with path.open("r", encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)

            if not reader.fieldnames:
                return False, "CSV headers are missing."

            columns = {
                column.strip().lower()
                for column in reader.fieldnames
                if column
            }

            missing = REQUIRED_COLUMNS - columns

            if missing:
                return False, f"Missing required columns: {sorted(missing)}"

            rows = list(reader)

            if not rows:
                return False, "CSV contains no prospect records."

            return True, f"CSV validation passed. Records: {len(rows)}"

    except (UnicodeDecodeError, csv.Error, OSError) as error:
        return False, f"Unable to read CSV: {error}"


if __name__ == "__main__":
    test_file = Path(__file__).parent / "test_prospects.csv"

    test_file.write_text(
        "company,contact_name,business_email\n"
        "Acme Technologies,John Smith,john@acme.com\n"
        "Bright Solutions,Mary Jones,mary@bright.com\n",
        encoding="utf-8"
    )

    valid, message = validate_csv(test_file)

    print("CSV VALIDATION:", "PASSED" if valid else "FAILED")
    print(message)
