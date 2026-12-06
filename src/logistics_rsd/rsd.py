"""Read and validate an OSMT batch-import CSV."""

from __future__ import annotations

import csv
import re
from importlib import resources
from pathlib import Path

HEADER = [
    "RSD Name",
    "Authors",
    "Skill Statement",
    "Categories",
    "Keywords",
    "Standards",
    "Certifications",
    "Occupation Major Groups",
    "Occupation Minor Groups",
    "Broad Occupations",
    "Detailed Occupations",
    "O*NET Job Codes",
    "Employers",
    "Alignment Name",
    "Alignment URL",
    "Alignment Framework",
]
SOC = re.compile(r"^\d{2}-\d{4}$")
ONET = re.compile(r"^\d{2}-\d{4}\.\d{2}$")
SEPARATOR = ";"


def bundled() -> Path:
    with resources.as_file(
        resources.files("logistics_rsd").joinpath("data/logistics-rsds.csv")
    ) as p:
        return p


def read(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        return list(reader.fieldnames or []), list(reader)


def validate(header: list[str], rows: list[dict[str, str]]) -> list[str]:
    problems = []
    if header[: len(HEADER)] != HEADER:
        problems.append("header does not match OSMT's batch-import columns")
    names: set[str] = set()
    for i, r in enumerate(rows, start=2):
        name = r.get("RSD Name", "").strip()
        if not name or not r.get("Skill Statement", "").strip():
            problems.append(f"line {i}: name and skill statement are required")
        if name in names:
            problems.append(f"line {i}: duplicate name {name!r}")
        names.add(name)
        statement = r.get("Skill Statement", "")
        if statement and not statement.rstrip().endswith("."):
            problems.append(f"line {i}: a skill statement is one sentence ending with a period")
        for col in (
            "Occupation Major Groups",
            "Occupation Minor Groups",
            "Broad Occupations",
            "Detailed Occupations",
        ):
            for code in filter(None, (c.strip() for c in r.get(col, "").split(SEPARATOR))):
                if not SOC.match(code):
                    problems.append(f"line {i}: {col} code {code!r} is not a SOC code")
        for code in filter(
            None, (c.strip() for c in r.get("O*NET Job Codes", "").split(SEPARATOR))
        ):
            if not ONET.match(code):
                problems.append(f"line {i}: O*NET code {code!r} is malformed")
            detailed = r.get("Detailed Occupations", "")
            if code[:7] not in detailed:
                problems.append(
                    f"line {i}: O*NET code {code} does not sit in its detailed occupation"
                )
    return problems
