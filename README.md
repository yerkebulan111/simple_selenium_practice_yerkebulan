# Simple Selenium Webdriver Practice

Selenium WebDriver test suite in Python (`pytest`).

## Test Scenarios
* **Search:** Searches products on Automation Exercise (`https://www.automationexercise.com/products`) and verifies results are displayed.
* **Login & Logout:** Signs in and signs out on SauceDemo (`https://www.saucedemo.com/`) using the demo `standard_user` account, asserting both states.
* **Flight Booking:** Completes a flight reservation flow on BlazeDemo (`https://blazedemo.com/`) with page title checkpoints.
* **Locators:** Uses CSS selectors and relative XPath expressions alongside standard locators.

## Setup
```bash
python -m venv .venv

# Windows PowerShell: 
.venv\Scripts\Activate.ps1
# WSL / Linux:        
source .venv/bin/activate

pip install -r requirements.txt
```

## Run Tests
```bash
pytest -v --html=report.html --self-contained-html
```
