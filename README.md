# QA Automation Project (UI + API + CI)

![Python tests](https://github.com/Teodor82/qa-automation-sample-dialog-systems/actions/workflows/python-tests.yml/badge.svg)

Compact test automation project covering:
- **UI:** Selenium + Pytest (login success & invalid credentials)
- **API:** `requests` (REST GET validation)
- **CI:** GitHub Actions (runs on each push)

## Run (Windows)
```bash
python -m venv .venv && .venv\Scripts\activate
pip install -r requirements.txt
pytest -q
```

## Tests
- `tests/test_login_demo.py` → `test_login_success`, `test_login_invalid_credentials`
- `tests/test_api_demo.py` → `test_public_api_get`

## Next
Add Page Object Model, data-driven tests, API schema validation, Allure reports, and cloud/browser matrix.


