"""Offline deterministic test case ledger for QA.

Pure Python stdlib, no third-party runtime dependencies.
"""

from . import export, models, registry
from .models import (
    BLOCKED,
    DRAFT,
    EXECUTING,
    FAILED,
    P0,
    P1,
    P2,
    P3,
    PASSED,
    PRIORITIES,
    READY,
    STATUSES,
    TestCase,
)
from .registry import CaseRegistry, DuplicateCaseError

__version__ = "0.1.0"

__all__ = [
    "export",
    "models",
    "registry",
    "BLOCKED",
    "DRAFT",
    "EXECUTING",
    "FAILED",
    "P0",
    "P1",
    "P2",
    "P3",
    "PASSED",
    "PRIORITIES",
    "READY",
    "STATUSES",
    "TestCase",
    "CaseRegistry",
    "DuplicateCaseError",
    "__version__",
]
