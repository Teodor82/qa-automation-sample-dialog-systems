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


