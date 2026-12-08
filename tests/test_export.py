from qa_case_manager.export import to_csv, to_markdown
from qa_case_manager.models import TestCase


def sample():
    return [
        TestCase("TC-001", "Valid login", "auth", tags=["smoke"], owner="alice"),
        TestCase("TC-002", 'Order, "quoted" total', "order", owner="bob"),
    ]


def test_markdown_has_header_and_rows():
    md = to_markdown(sample())
    assert "| ID | Title | Module | Priority | Status | Owner | Tags |" in md
    assert "TC-001" in md
    assert "smoke" in md
    assert md.count("\n| TC-") == 2


def test_markdown_empty():
    assert to_markdown([]) == "_No test cases._"


def test_csv_header_and_rows():
    csv_text = to_csv(sample())
    lines = csv_text.splitlines()
    assert lines[0] == "id,title,module,priority,status,owner,tags"
    assert "TC-001,Valid login,auth" in lines[1]


def test_csv_quotes_comma_and_quote():
    csv_text = to_csv(sample())
    # The second title contains a comma and a double quote, so it must be quoted.
    assert '"Order, ""quoted"" total"' in csv_text
