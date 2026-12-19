"""Tests for engineering documentation requirements."""

from pathlib import Path

from automation.validate_documentation import find_missing_documents

ROOT = Path(__file__).resolve().parents[1]


def test_required_documents_exist():
    """Verify required governance documents are available."""
    assert find_missing_documents(ROOT) == []


def test_missing_document_detection(tmp_path: Path):
    """Verify missing documents are reported."""
    missing = find_missing_documents(tmp_path)

    assert "README.md" in missing
    assert "CONTRIBUTING.md" in missing