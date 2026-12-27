# SauceDemo cart and checkout tests

Six Playwright tests verify cart contents, item removal, subtotals and cancellation
on [SauceDemo](https://www.saucedemo.com/). The tests reach Checkout Overview
without placing an order.

## Requirements

Python 3.10+ with pip and venv, internet access, and an interactive terminal.
[requirements.txt](requirements.txt) pins Playwright, pytest and pytest-playwright.

## First run

From the repository root, create and activate a virtual environment.

| Platform | Create | Activate |
| --- | --- | --- |
| Linux / macOS | `python3 -m venv .venv` | `source .venv/bin/activate` |
| Windows PowerShell | `py -m venv .venv` | `.\.venv\Scripts\Activate.ps1` |

Install the dependencies and Chromium once per environment.

```bash
python -m pip install -r requirements.txt
python -m playwright install chromium
```

## Run the suite

With the environment active, run all six tests in headless Chromium.

```bash
python -m pytest -v -rA --tb=short
```

For a visible browser, append `--headed --slowmo 600`.
When prompted, enter the public demo username `standard_user` and password `secret_sauce`.

**Expected result for `standard_user` with BUG-002 present:** `5 passed, 1 xfailed`.
The four-item subtotal displays `$105.96000000000001` instead of `$105.96`.
Only this exact mismatch is marked as an expected failure.
Other demo accounts can fail earlier when adding products or entering checkout details.

[GitHub Actions](https://github.com/Shagato/saucedemo-checkout-tests/actions/workflows/playwright.yml) · [QA workbook](qa-evidence/QA-Report.xlsx) · [Screenshots](qa-evidence/screenshots/)
