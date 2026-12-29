# Automation Exercise UI Tests

UI tests for [automationexercise.com](https://automationexercise.com/) using Playwright, Python and pytest, with the Page Object Model.

## Covered
- Signup and account deletion
- Invalid login
- Product search, including a no-match case

## Run
```
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
playwright install chromium
pytest --headed
```