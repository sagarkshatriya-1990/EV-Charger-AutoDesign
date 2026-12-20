"""Validate EV charger engineering requirements."""

import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIREMENTS_FILE = (
    ROOT / "docs" / "requirements" / "requirements.csv"
)

REQUIRED_COLUMNS = {
    "id",
    "category",
    "requirement",
    "verification",
    "status",
}

VALID_METHODS = {
    "Analysis",
    "Inspection",
    "Simulation",
    "Test",
}

VALID_STATUSES = {
    "Draft",
    "Proposed",
    "Approved",
    "Verified",
}


def validate_requirements(path):
    """Return a list of detected requirement errors."""

    errors = []

    if not path.is_file():
        return [f"Missing requirements file: {path}"]

    with path.open(
        "r",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        reader = csv.DictReader(file)

        columns = set(reader.fieldnames or [])

        if not REQUIRED_COLUMNS.issubset(columns):
            return ["Required CSV columns are missing"]

        seen_ids = set()
        row_count = 0

        for row_number, row in enumerate(reader, start=2):
            row_count += 1

            req_id = (row.get("id") or "").strip()

            if not re.fullmatch(
                r"SYS-REQ-\d{3}",
                req_id
            ):
                errors.append(
                    f"Row {row_number}: Invalid requirement ID"
                )

            if req_id in seen_ids:
                errors.append(
                    f"Row {row_number}: Duplicate ID {req_id}"
                )

            seen_ids.add(req_id)

            for column in REQUIRED_COLUMNS:
                if not (row.get(column) or "").strip():
                    errors.append(
                        f"Row {row_number}: Empty {column}"
                    )

            if row.get("verification") not in VALID_METHODS:
                errors.append(
                    f"Row {row_number}: Invalid verification method"
                )

            if row.get("status") not in VALID_STATUSES:
                errors.append(
                    f"Row {row_number}: Invalid status"
                )

        if row_count == 0:
            errors.append("Requirements database is empty")

    return errors


def main():
    """Run validation and print the result."""

    errors = validate_requirements(REQUIREMENTS_FILE)

    if errors:
        print("Requirements validation FAILED")

        for error in errors:
            print(error)

        return 1

    print("Requirements validation PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
