"""Tests for the expected multidisciplinary repository structure."""

from pathlib import Path

from automation.bootstrap_repository import REQUIRED_DIRECTORIES


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]


def test_required_directories_exist() -> None:
    """Every controlled engineering area must exist in the repository."""
    missing = [
        directory
        for directory in REQUIRED_DIRECTORIES
        if not (REPOSITORY_ROOT / directory).is_dir()
    ]

    assert not missing, f"Missing required directories: {missing}"


def test_root_readme_exists() -> None:
    """The repository must provide a recruiter-facing entry point."""
    assert (REPOSITORY_ROOT / "README.md").is_file()