"""Test case model and allowed priority / status values.

Pure Python standard library, no third-party dependencies.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterable

# Priority levels, ordered from highest to lowest.
P0 = "P0"
P1 = "P1"
P2 = "P2"
P3 = "P3"
PRIORITIES = (P0, P1, P2, P3)
_PRIORITY_RANK = {P0: 0, P1: 1, P2: 2, P3: 3}

# Lifecycle statuses a case can be in.
DRAFT = "draft"
READY = "ready"
EXECUTING = "executing"
PASSED = "passed"
FAILED = "failed"
BLOCKED = "blocked"
STATUSES = (DRAFT, READY, EXECUTING, PASSED, FAILED, BLOCKED)


def normalize_tags(tags: Iterable[str]) -> tuple[str, ...]:
    """Lower-case, strip, drop blanks and de-duplicate while preserving order."""
    seen: dict[str, None] = {}
    for raw in tags:
        tag = str(raw).strip().lower()
        if tag and tag not in seen:
            seen[tag] = None
    return tuple(seen.keys())


@dataclass(frozen=True)
class TestCase:
    """A single managed test case.

    Attributes:
        case_id: Stable unique identifier (e.g. ``TC-001``).
        title: Short human-readable case title.
        module: Feature or module the case belongs to.
        priority: One of ``PRIORITIES``.
        status: One of ``STATUSES``.
        tags: Free-form labels, normalized to lower-case.
        description: Optional detailed steps / preconditions.
        owner: Optional responsible person.
    """

    case_id: str
    title: str
    module: str
    priority: str = P2
    status: str = DRAFT
    tags: tuple[str, ...] = field(default_factory=tuple)
    description: str = ""
    owner: str = ""

    __test__ = False

    def __post_init__(self) -> None:
        case_id = self.case_id.strip()
        title = self.title.strip()
        if not case_id:
            raise ValueError("case_id must not be empty")
        if not title:
            raise ValueError("title must not be empty")
        if self.priority not in PRIORITIES:
            raise ValueError(f"invalid priority: {self.priority!r}")
        if self.status not in STATUSES:
            raise ValueError(f"invalid status: {self.status!r}")
        normalized_tags = normalize_tags(self.tags)
        object.__setattr__(self, "case_id", case_id)
        object.__setattr__(self, "title", title)
        object.__setattr__(self, "tags", normalized_tags)

    @property
    def priority_rank(self) -> int:
        """Lower rank means higher priority."""
        return _PRIORITY_RANK[self.priority]

    def has_tag(self, tag: str) -> bool:
        return tag.strip().lower() in self.tags

    def title_lower(self) -> str:
        return self.title.strip().lower()
