"""Automated tests for requirements validation."""

from pathlib import Path

from automation.validate_requirements import (
    validate_requirements,
)

ROOT = Path(__file__).resolve().parents[1]


def test_requirements_database():
    """Check the real requirements database."""

    path = (
        ROOT
        / "docs"
        / "requirements"
        / "requirements.csv"
    )

    errors = validate_requirements(path)

    assert errors == []


def test_missing_database(tmp_path):
    """Check detection of a missing database."""

    missing_file = tmp_path / "missing.csv"

    errors = validate_requirements(missing_file)

    assert len(errors) > 0


def test_duplicate_requirement_ids(tmp_path):
    """Check detection of duplicate requirements."""

    file_path = tmp_path / "requirements.csv"

    file_path.write_text(
        "id,category,requirement,verification,status\n"
        "SYS-REQ-001,Power,Test requirement,Test,Draft\n"
        "SYS-REQ-001,Power,Another requirement,Test,Draft\n",
        encoding="utf-8",
    )

    errors = validate_requirements(file_path)

    assert any(
        "Duplicate ID" in error
        for error in errors
    )