"""Validate required engineering governance documents."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "README.md",
    "ROADMAP.md",
    "CONTRIBUTING.md",
    "docs/project_charter.md",
    "docs/development_standards.md",
    "docs/architecture/decision_template.md",
    ".github/ISSUE_TEMPLATE/engineering_task.md",
    ".github/pull_request_template.md",
]


def find_missing_documents(root: Path) -> list[str]:
    """Return missing or empty required documentation files."""
    missing = []

    for relative_path in REQUIRED_FILES:
        file_path = root / relative_path

        if not file_path.is_file():
            missing.append(relative_path)
        elif not file_path.read_text(encoding="utf-8").strip():
            missing.append(relative_path)

    return missing


def main() -> int:
    missing = find_missing_documents(ROOT)

    if missing:
        print("Documentation validation failed.")

        for path in missing:
            print(f"Missing or empty: {path}")

        return 1

    print("Documentation validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
