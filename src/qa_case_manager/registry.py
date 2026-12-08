"""In-memory test case registry: add, filter, sort, de-duplicate, summarize."""

from __future__ import annotations

from collections import OrderedDict
from typing import Optional

from .models import PRIORITIES, STATUSES, TestCase


class DuplicateCaseError(ValueError):
    """Raised when a case with the same id is added twice."""


class CaseRegistry:
    """Holds ``TestCase`` objects keyed by ``case_id``."""

    def __init__(self) -> None:
        self._cases: OrderedDict[str, TestCase] = OrderedDict()

    def add(self, case: TestCase) -> TestCase:
        if case.case_id in self._cases:
            raise DuplicateCaseError(f"case {case.case_id!r} already exists")
        self._cases[case.case_id] = case
        return case

    def get(self, case_id: str) -> Optional[TestCase]:
        return self._cases.get(case_id)

    def remove(self, case_id: str) -> bool:
        if case_id in self._cases:
            del self._cases[case_id]
            return True
        return False

    def all(self) -> list[TestCase]:
        return list(self._cases.values())

    def __len__(self) -> int:
        return len(self._cases)

    def filter(
        self,
        module: Optional[str] = None,
        priority: Optional[str] = None,
        status: Optional[str] = None,
        owner: Optional[str] = None,
        tag: Optional[str] = None,
        title_contains: Optional[str] = None,
    ) -> list[TestCase]:
        """Return cases matching every supplied condition (AND)."""
        owner_norm = owner.strip().lower() if owner is not None else None
        needle = title_contains.strip().lower() if title_contains else None
        result: list[TestCase] = []
        for case in self._cases.values():
            if module is not None and case.module != module:
                continue
            if priority is not None and case.priority != priority:
                continue
            if status is not None and case.status != status:
                continue
            if owner_norm is not None and case.owner.strip().lower() != owner_norm:
                continue
            if tag is not None and not case.has_tag(tag):
                continue
            if needle is not None and needle not in case.title_lower():
                continue
            result.append(case)
        return result

    def sort(
        self,
        cases: Optional[list[TestCase]] = None,
        by: str = "priority",
    ) -> list[TestCase]:
        """Sort cases.

        ``by="priority"`` orders by priority rank then case id.
        ``by="id"`` orders by case id only.
        """
        cases = list(self._cases.values() if cases is None else cases)
        if by == "id":
            cases.sort(key=lambda c: c.case_id)
        elif by == "priority":
            cases.sort(key=lambda c: (c.priority_rank, c.case_id))
        else:
            raise ValueError(f"unknown sort key: {by!r}")
        return cases

    def duplicates(self) -> dict[str, list[str]]:
        """Group case ids whose normalized title repeats.

        Returns a mapping of normalized title to the list of case ids; only
        titles occurring more than once are included.
        """
        groups: dict[str, list[str]] = {}
        for case in self._cases.values():
            groups.setdefault(case.title_lower(), []).append(case.case_id)
        return {title: ids for title, ids in groups.items() if len(ids) > 1}

    def summary(self) -> dict[str, dict[str, int]]:
        """Count cases by priority, status and module."""
        by_priority: dict[str, int] = {p: 0 for p in PRIORITIES}
        by_status: dict[str, int] = {s: 0 for s in STATUSES}
        by_module: dict[str, int] = {}
        for case in self._cases.values():
            by_priority[case.priority] += 1
            by_status[case.status] += 1
            by_module[case.module] = by_module.get(case.module, 0) + 1
        return {"total": len(self._cases), "by_priority": by_priority,
                "by_status": by_status, "by_module": by_module}
