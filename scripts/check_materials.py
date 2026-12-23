"""Validate required ChurnSight ML artifacts, Markdown links, and notebook integrity."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "README.md",
    "CONTRIBUTING.md",
    "PRODUCT.md",
    "DESIGN.md",
    "requirements.txt",
    ".gitignore",
    ".gitattributes",
    ".env.example",
    ".github/pull_request_template.md",
    "frontend/index.html",
    "docs/UNIFIED_CONCEPT.md",
    "docs/PROJECT_PLAN.md",
    "docs/original/ChurnSight_ML_Original_Concept.docx",
    "docs/research/Model_Selection_Benchmark_Report.docx",
    "docs/research/IEEE_Paper_Churn_Benchmark.docx",
    "notebooks/churn_benchmark.ipynb",
]


def main() -> None:
    errors: list[str] = []

    for rel in REQUIRED_FILES:
        if not (ROOT / rel).is_file():
            errors.append(f"Missing required file: {rel}")

    # Validate local Markdown links
    md_files = sorted(ROOT.rglob("*.md"))
    for md in md_files:
        text = md.read_text(encoding="utf-8")
        for target in re.findall(r"!?\[[^\]]*\]\(([^)]+)\)", text):
            if target.startswith(("http:", "https:", "#", "mailto:")):
                continue
            path_part = target.split("#")[0].strip()
            if path_part and not (md.parent / path_part).exists():
                errors.append(
                    f"Broken local link in {md.relative_to(ROOT).as_posix()}: {target}"
                )

    # Validate notebook JSON structure
    nb_path = ROOT / "notebooks/churn_benchmark.ipynb"
    if nb_path.is_file():
        try:
            nb = json.loads(nb_path.read_text(encoding="utf-8"))
            if "cells" not in nb or not isinstance(nb["cells"], list) or not nb["cells"]:
                errors.append("Notebook notebooks/churn_benchmark.ipynb has no cells")
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in notebooks/churn_benchmark.ipynb: {exc}")

    if errors:
        raise SystemExit("\n".join(errors))

    print(
        f"PASS: {len(REQUIRED_FILES)} required artifacts, "
        f"{len(md_files)} Markdown files, and benchmark notebook verified."
    )


if __name__ == "__main__":
    main()
