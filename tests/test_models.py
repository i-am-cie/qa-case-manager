import pytest

from qa_case_manager.models import (
    P0,
    P1,
    P2,
    P3,
    DRAFT,
    TestCase,
    normalize_tags,
)


def test_defaults():
    case = TestCase(case_id="TC-001", title="Login with valid password", module="auth")
    assert case.priority == P2
    assert case.status == DRAFT
    assert case.tags == ()
    assert case.owner == ""


def test_tags_are_normalized():
    case = TestCase(
        case_id="TC-002",
        title="Reset password",
        module="auth",
        tags=[" Regression ", "regression", "SMOKE", ""],
    )
    assert case.tags == ("regression", "smoke")


def test_empty_case_id_rejected():
    with pytest.raises(ValueError):
        TestCase(case_id="   ", title="Some case", module="auth")


def test_empty_title_rejected():
    with pytest.raises(ValueError):
        TestCase(case_id="TC-003", title="", module="auth")


def test_invalid_priority_rejected():
    with pytest.raises(ValueError):
        TestCase(case_id="TC-004", title="x", module="auth", priority="P9")


def test_invalid_status_rejected():
    with pytest.raises(ValueError):
        TestCase(case_id="TC-005", title="x", module="auth", status="done")


def test_priority_rank_order():
    ranks = {p: TestCase(case_id=f"TC-{p}", title="t", module="m", priority=p).priority_rank
             for p in (P0, P1, P2, P3)}
    assert ranks[P0] < ranks[P1] < ranks[P2] < ranks[P3]


def test_has_tag_is_case_insensitive():
    case = TestCase(case_id="TC-006", title="t", module="m", tags=["Smoke"])
    assert case.has_tag("smoke")
    assert not case.has_tag("regression")


def test_normalize_tags_helper():
    assert normalize_tags([" A ", "a", "b", "  "]) == ("a", "b")
