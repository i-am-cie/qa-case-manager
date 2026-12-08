"""Render managed cases as Markdown tables or CSV text."""

from __future__ import annotations

import csv
import io
from typing import Iterable

from .models import TestCase

_HEADERS = ("ID", "Title", "Module", "Priority", "Status", "Owner", "Tags")


def to_markdown(cases: Iterable[TestCase]) -> str:
    cases = list(cases)
    if not cases:
        return "_No test cases._"

    def esc(text: str) -> str:
        return text.replace("|", "\\|").strip()

    lines = ["| " + " | ".join(_HEADERS) + " |",
             "| " + " | ".join("---" for _ in _HEADERS) + " |"]
    for case in cases:
        row = (
            case.case_id,
            esc(case.title),
            esc(case.module),
            case.priority,
            case.status,
            esc(case.owner),
            ", ".join(case.tags),
        )
        lines.append("| " + " | ".join(row) + " |")
    return "\n".join(lines)


def to_csv(cases: Iterable[TestCase]) -> str:
    """Return CSV text with RFC 4180 quoting handled by the stdlib ``csv`` module."""
    buffer = io.StringIO()
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerow(["id", "title", "module", "priority", "status", "owner", "tags"])
    for case in cases:
        writer.writerow([
            case.case_id,
            case.title,
            case.module,
            case.priority,
            case.status,
            case.owner,
            ";".join(case.tags),
        ])
    return buffer.getvalue()
