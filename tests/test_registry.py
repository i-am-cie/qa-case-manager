import pytest

from qa_case_manager.models import FAILED, P0, P1, P2, PASSED, READY, TestCase
from qa_case_manager.registry import CaseRegistry, DuplicateCaseError


def make_registry() -> CaseRegistry:
    reg = CaseRegistry()
    reg.add(TestCase("TC-001", "Valid login", "auth", priority=P0, status=READY,
                     tags=["smoke"], owner="alice"))
    reg.add(TestCase("TC-002", "Locked account", "auth", priority=P2, status=FAILED,
                     tags=["regression"], owner="bob"))
    reg.add(TestCase("TC-003", "Checkout total", "order", priority=P1, status=PASSED,
                     tags=["smoke"], owner="alice"))
    return reg


def test_add_get_and_len():
    reg = make_registry()
    assert len(reg) == 3
    assert reg.get("TC-001").title == "Valid login"
    assert reg.get("TC-999") is None


def test_duplicate_id_rejected():
    reg = CaseRegistry()
    reg.add(TestCase("TC-001", "First", "m"))
    with pytest.raises(DuplicateCaseError):
        reg.add(TestCase("TC-001", "Second", "m"))


def test_remove():
    reg = make_registry()
    assert reg.remove("TC-002") is True
    assert reg.remove("TC-002") is False
    assert len(reg) == 2


def test_filter_by_module():
    reg = make_registry()
    ids = [c.case_id for c in reg.filter(module="auth")]
    assert ids == ["TC-001", "TC-002"]


def test_filter_by_priority():
    reg = make_registry()
    ids = [c.case_id for c in reg.filter(priority=P0)]
    assert ids == ["TC-001"]


def test_filter_by_status():
    reg = make_registry()
    ids = [c.case_id for c in reg.filter(status=FAILED)]
    assert ids == ["TC-002"]


def test_filter_by_owner_case_insensitive():
    reg = make_registry()
    ids = [c.case_id for c in reg.filter(owner="ALICE")]
    assert ids == ["TC-001", "TC-003"]


def test_filter_by_tag():
    reg = make_registry()
    ids = [c.case_id for c in reg.filter(tag="smoke")]
    assert ids == ["TC-001", "TC-003"]


def test_filter_by_title_substring():
    reg = make_registry()
    ids = [c.case_id for c in reg.filter(title_contains="LOGIN")]
    assert ids == ["TC-001"]


def test_filter_combines_conditions_with_and():
    reg = make_registry()
    ids = [c.case_id for c in reg.filter(module="auth", tag="smoke")]
    assert ids == ["TC-001"]


def test_sort_by_priority_then_id():
    reg = make_registry()
    ordered = [c.case_id for c in reg.sort(by="priority")]
    assert ordered == ["TC-001", "TC-003", "TC-002"]


def test_sort_by_id():
    reg = make_registry()
    ordered = [c.case_id for c in reg.sort(by="id")]
    assert ordered == ["TC-001", "TC-002", "TC-003"]


def test_sort_rejects_unknown_key():
    reg = make_registry()
    with pytest.raises(ValueError):
        reg.sort(by="owner")


def test_duplicates_detect_repeated_titles():
    reg = CaseRegistry()
    reg.add(TestCase("TC-001", "Same title", "m"))
    reg.add(TestCase("TC-002", "same Title", "m"))
    reg.add(TestCase("TC-003", "Unique", "m"))
    dups = reg.duplicates()
    assert dups == {"same title": ["TC-001", "TC-002"]}


def test_summary_counts():
    reg = make_registry()
    summary = reg.summary()
    assert summary["total"] == 3
    assert summary["by_priority"][P0] == 1
    assert summary["by_priority"][P1] == 1
    assert summary["by_priority"][P2] == 1
    assert summary["by_status"][FAILED] == 1
    assert summary["by_status"][PASSED] == 1
    assert summary["by_module"]["auth"] == 2
    assert summary["by_module"]["order"] == 1
