"""Create and validate the EV Charger AutoDesign repository structure.

This script is intentionally dependency-free so that a new contributor can
bootstrap the repository using only Python.
"""

from __future__ import annotations

import argparse
from pathlib import Path

REQUIRED_DIRECTORIES = (
    "docs/requirements",
    "docs/architecture",
    "docs/calculations",
    "docs/control_design",
    "docs/thermal",
    "docs/validation",
    "docs/design_reviews",
    "cad/cadquery",
    "cad/build123d",
    "circuit/ngspice",
    "circuit/pyspice",
    "control/python_control",
    "thermal/openfoam",
    "mechanical/calculix",
    "modelica",
    "automation",
    "ai_agent",
    "tests",
)

SECTION_DESCRIPTIONS = {
    "docs": "Engineering documentation, decisions, calculations, and reports.",
    "cad": "Parametric mechanical CAD source models.",
    "circuit": "Power-electronics circuit models and simulation automation.",
    "control": "Control-system models, analysis, and generated results.",
    "thermal": "Thermal simulation cases and automation.",
    "mechanical": "Structural simulation models and validation.",
    "modelica": "System-level OpenModelica models.",
    "automation": "Cross-domain workflow and repository automation.",
    "ai_agent": "AI-assisted engineering prototype and evaluation.",
    "tests": "Automated repository, unit, and integration tests.",
}


def repository_root() -> Path:
    """Return the repository root based on this script's location."""
    return Path(__file__).resolve().parents[1]


def create_readme(directory: Path, title: str, description: str) -> None:
    """Create a small README when one does not already exist."""
    readme = directory / "README.md"

    if readme.exists():
        return

    content = (
        f"# {title}\n\n"
        f"{description}\n\n"
        "## Status\n\n"
        "Initial repository structure created. Engineering content will be "
        "added through controlled project milestones.\n"
    )
    readme.write_text(content, encoding="utf-8")


def create_structure(root: Path) -> None:
    """Create required directories and top-level documentation files."""
    for relative_directory in REQUIRED_DIRECTORIES:
        directory = root / relative_directory
        directory.mkdir(parents=True, exist_ok=True)
        create_readme(
            directory=directory,
            title=relative_directory.replace("/", " ").replace("_", " ").title(),
            description=SECTION_DESCRIPTIONS.get(
                relative_directory.split("/", maxsplit=1)[0],
                "Engineering content for this repository area.",
            ),
        )

    for section, description in SECTION_DESCRIPTIONS.items():
        create_readme(
            directory=root / section,
            title=section.replace("_", " ").title(),
            description=description,
        )


def missing_directories(root: Path) -> list[str]:
    """Return required directories that are absent from the repository."""
    return [
        relative_directory
        for relative_directory in REQUIRED_DIRECTORIES
        if not (root / relative_directory).is_dir()
    ]


def main() -> int:
    """Run repository creation or validation from the command line."""
    parser = argparse.ArgumentParser(
        description="Bootstrap or validate the EV Charger AutoDesign repository."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Validate the repository without creating missing directories.",
    )
    arguments = parser.parse_args()
    root = repository_root()

    if not arguments.check:
        create_structure(root)

    missing = missing_directories(root)

    if missing:
        print("Repository validation failed.")
        for directory in missing:
            print(f"  Missing: {directory}")
        return 1

    print(f"Repository structure is valid: {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())