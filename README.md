# qa-case-manager

Offline, deterministic test case ledger for QA work. Pure Python standard
library — no database, no API keys, no third-party runtime dependency.

Part of the QA helper toolkit:

- [qa-data-factory](https://github.com/i-am-cie/qa-data-factory) — test data, validators, boundary values, masking
- [qa-coverage-matrix](https://github.com/i-am-cie/qa-coverage-matrix) — requirement-to-case coverage
- [qa-bug-tracker](https://github.com/i-am-cie/qa-bug-tracker) — defect ledger, state machine, duplicates, aggregation
- [qa-assertions](https://github.com/i-am-cie/qa-assertions) — reusable numeric/text/collection/mapping checks
- [qa-config-check](https://github.com/i-am-cie/qa-config-check) — schema-based config validation, environment parsing
- [qa-report-parser](https://github.com/i-am-cie/qa-report-parser) — JUnit/pytest report parsing
- **qa-case-manager** — case registry, priority/status/tag filtering, sorting, de-duplication, Markdown/CSV export

## Features

- **Case model** — stable id, title, module, priority (`P0`–`P3`), lifecycle status (`draft`/`ready`/`executing`/`passed`/`failed`/`blocked`), normalized tags, owner and description.
- **Registry** — add, get, remove; duplicate case ids are rejected.
- **Filtering** — combine module, priority, status, owner, tag and title substring (AND semantics).
- **Sorting** — by priority rank then id, or by id only.
- **De-duplication** — detect repeated normalized titles.
- **Summary** — counts by priority, status and module.
- **Export** — Markdown table or CSV with RFC 4180 quoting.

## Install

No install required for use: add `src/` to `PYTHONPATH`, or install in editable mode.

```bash
pip install -r requirements-dev.txt   # pytest only, for tests
```

## Quick start

```python
from qa_case_manager.models import P0, READY, TestCase
from qa_case_manager.registry import CaseRegistry
from qa_case_manager.export import to_markdown

reg = CaseRegistry()
reg.add(TestCase("TC-001", "Valid login", "auth", priority=P0,
                 status=READY, tags=["smoke"], owner="alice"))
reg.add(TestCase("TC-002", "Locked account", "auth", tags=["regression"]))

core = reg.filter(tag="smoke")
print(to_markdown(core))
print(reg.summary())
```

## Layout

```
src/qa_case_manager/
  models.py   # TestCase, priorities, statuses, tag normalization
  registry.py # CaseRegistry: filter, sort, duplicates, summary
  export.py   # Markdown table and CSV renderers
tests/
  test_models.py
  test_registry.py
  test_export.py
```

## Tests

```bash
pytest tests/ -q
```

CI runs the same suite on push and pull request to `main` (Ubuntu, Python 3.12).

## License

MIT © 2026 cie
