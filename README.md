# SauceDemo cart and checkout tests

These six tests use Python, Playwright and pytest to check that a shopper can add
products to the cart and reach Checkout Overview on [SauceDemo](https://www.saucedemo.com/).
The tests stop before placing an order.

## First run in VS Code

### 1. Open the project

1. Install [Python](https://www.python.org/downloads/) with pip and
   [VS Code](https://code.visualstudio.com/download) if needed. Python 3.13
   is the version used on GitHub. The packages require Python 3.10 or later.
2. On GitHub, select **Code → Download ZIP** and extract the ZIP. If you
   already have the project, use your existing folder.
3. In VS Code, select **File → Open Folder**. Open the folder that contains
   `requirements.txt`, `pytest.ini` and `test_cart.py`.
4. Select **Terminal → New Terminal**. Run each command below in that terminal,
   one line at a time. Keep the same terminal open until the tests finish.

### 2. Set up Python once

Choose the commands for your operating system. Check the Python version on
the first line before continuing. The next two lines create and activate
`.venv`, a folder that keeps this project's packages together.

**Windows** — In the terminal dropdown next to **+**, select **Command Prompt**.

```bat
py --version
py -m venv .venv
.venv\Scripts\activate.bat
```

**macOS or Linux** — Use Bash or Zsh.

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
```

**All systems** — Install the test packages and the Chromium browser.
You need an internet connection for setup and testing.

```bash
python -m pip install -r requirements.txt
python -m playwright install chromium
```

### 3. Watch one test

```bash
python -m pytest -v -k two_items --headed --slowmo 600
```

When the terminal asks for a username, type `standard_user` and press Enter.
Then type `secret_sauce` and press Enter. The password stays hidden while you
type. These are public demo credentials listed on the SauceDemo login page.

Chromium opens, adds a Backpack and a Bike Light, checks the cart and opens
Checkout Overview. The test checks that the two items cost **$39.98** before tax.
The browser closes automatically. Look for **1 passed, 5 deselected** in the
terminal. The other five tests were left out by `-k two_items`.

### 4. Run all six tests

```bash
python -m pytest -v -rx --screenshot only-on-failure
```

Enter the same demo login when prompted. This time the browser runs in the
background. To watch all six tests, add `--headed --slowmo 600` to the command.

- **5 passed, 1 xfailed** means the suite reproduced the known subtotal issue below.
- **6 passed** means the subtotal also displayed correctly on this run.
- **FAILED** means a check needs investigation. Look for the test name and the
  expected and actual values in the terminal.

To try another demo account, run the command again. A rejected login stops
the whole run. Other demo accounts can produce different results.

## Next time

Open the same folder and a new terminal. Run just the activation command
for your system, then repeat step 3 or 4.

| Terminal | Activate the existing environment |
| --- | --- |
| Windows Command Prompt | `.venv\Scripts\activate.bat` |
| Windows PowerShell | `.\.venv\Scripts\Activate.ps1` |
| macOS or Linux | `source .venv/bin/activate` |

Type `deactivate` when finished.

## Reproduce the subtotal issue (BUG-002)

Add the Backpack, Bike Light, Bolt T-Shirt and Fleece Jacket in that order.
The prices add up to **$105.96**. Checkout Overview has displayed
**$105.96000000000001**. Only that exact result counts as an expected failure.

To see the difference as a regular failure, run this test with `--runxfail`
and the same `standard_user` login.

```bash
python -m pytest -v -k subtotal_precision --runxfail --screenshot only-on-failure
```

While the issue is present, expect **1 failed, 5 deselected**. Look for the
screenshot under `test-results/`. Copy any screenshots you want to keep
before starting another run.

## Test coverage

| Test | Main check |
| --- | --- |
| One, two and three products (three tests) | Cart count, product names, quantities, prices and subtotal match the selection. |
| Four products | The subtotal displays two decimal places. |
| Remove a product | Only the remaining item and its price reach checkout. |
| Cancel on Overview | Both products stay in the cart and checkout can restart. |

## Manual tests and evidence

Open [QA-Report.xlsx](qa-evidence/QA-Report.xlsx) in a spreadsheet app.
The three tabs cover bug reports, checkout cases and authentication API scenarios.
The API examples use a placeholder URL and have not been run.

Use the bug ID to find the corresponding [screenshots](qa-evidence/screenshots/).
For example, checkout case CO-11 links to BUG-002. Compare the
[subtotal on Overview](qa-evidence/screenshots/BUG-002-subtotal.png) with
the [Playwright failure screenshot](qa-evidence/screenshots/BUG-002-playwright.png).

## Where to start reading the code

Start with [test_two_items](test_cart.py). It lists the products and prices.
The shared `review_order` function adds each product and checks the cart and overview.

- [pages.py](pages.py) groups browser actions by page — Login, Products, Cart and Checkout.
- [conftest.py](conftest.py) asks for credentials once and starts each test in a fresh browser session.
- [pytest.ini](pytest.ini) lets pytest read the terminal prompts.

## GitHub Actions

The [workflow](.github/workflows/playwright.yml) runs all six tests on pushes
to `main` and pull requests targeting `main`. It uses the public demo login
through `SAUCE_DEMO_USERNAME` and `SAUCE_DEMO_PASSWORD`.

Open **Actions → Playwright tests** to view a run. Expand **test → Run Playwright tests**
to see the individual results. A successful run can include the expected failure above.

## Troubleshooting

- **Python command missing** — check that Python is installed, then reopen VS Code.
- **Cannot find requirements.txt** — open the folder containing that file and start a new terminal.
- **No module named pytest** — activate `.venv` and repeat the package installation in step 2.
- **Browser executable missing** — run `python -m playwright install chromium` in the active environment.
- **Missing browser libraries on Linux** — see the [Playwright system dependencies guide](https://playwright.dev/python/docs/browsers#install-system-dependencies).
- **No login prompt** — use the VS Code terminal and run the pytest command in step 3 or 4.
