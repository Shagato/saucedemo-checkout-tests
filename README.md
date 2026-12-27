# SauceDemo cart and checkout tests

This Python suite uses Playwright and pytest to verify the journey from
[SauceDemo](https://www.saucedemo.com/) product selection to Checkout Overview.
Each case starts in a fresh Chromium browser context with the account selected at the prompt.
No test submits an order.

## 1. Install dependencies

Open a terminal in the folder containing `requirements.txt`. Use Python 3.10
or newer, pip and an internet connection.
The following commands use Bash. Install the pinned packages and the
matching Chromium browser once per environment.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install chromium
```

On Windows PowerShell, use `py -m venv .venv` and `.\.venv\Scripts\Activate.ps1`
for the first two commands. The remaining commands are the same.

## 2. Run the tests

Use an interactive terminal. In a new terminal, activate the environment
again before running pytest. Chromium runs in the background by default.

```bash
python -m pytest -v -rx --screenshot only-on-failure
```

For the baseline run, enter `standard_user` and the public demo password
shown on the [SauceDemo login page](https://www.saucedemo.com/).
The prompt appears once per run. The password stays hidden as you type.

```text
SauceDemo authentication required
Use the demo credentials listed at https://www.saucedemo.com/
Enter username: standard_user
Enter password (hidden):
```

To switch accounts, run the same command again and enter a different
demo username. If SauceDemo rejects the login, the suite stops immediately
and displays the login error.
Check the demo credentials and run the command again. A failed checkout
assertion still allows the remaining tests to run. Other demo accounts may
produce different results.

| Purpose | Command |
| --- | --- |
| Watch the browser with a 600 ms delay | `python -m pytest -v --headed --slowmo 600` |
| Watch the two-product case | `python -m pytest -v --headed --slowmo 600 -k two_items` |
| List the six cases without opening a browser | `python -m pytest --collect-only -q` |

## 3. Reproduce the subtotal display defect (BUG-002)

The regression case adds the Backpack, Bike Light, Bolt T-Shirt and Fleece
Jacket in that order. The four prices add up to **$105.96**. Checkout
Overview displays **$105.96000000000001** in the Item total field.

To see the exact difference and capture a screenshot, run this case
with `--runxfail`. This makes pytest run the final price assertion even
when the known bug appears.

```bash
python -m pytest -v -k subtotal_precision --runxfail --headed --slowmo 600 --screenshot only-on-failure
```

While the defect is present, this command reports **1 failed** and exits
with a nonzero status. Look under `test-results/` for the screenshot.
Save any evidence you need before running the suite again.

### Reading the full suite results

- **5 passed, 1 xfailed** means the five other cases passed and the known
  subtotal mismatch was reproduced.
- **6 passed** means the subtotal also displayed correctly for this run.
- **FAILED** means a check failed outside the known result, or the
  known failure was run explicitly with `--runxfail`.

## GitHub Actions

The Playwright tests workflow runs on pushes to `main` and pull requests
targeting `main`. It can also be started from the Actions tab. The workflow
installs the pinned packages and Chromium, then runs the same six tests.

GitHub Actions supplies the public SauceDemo demo login through
`SAUCE_DEMO_USERNAME` and `SAUCE_DEMO_PASSWORD`. Running pytest in a terminal
still prompts for both values and hides the password.

## Coverage

| Scenario | Checks |
| --- | --- |
| One, two and three products (three cases) | Cart badge, exact product names, quantities, unit prices and checkout subtotal |
| Four products | Subtotal displayed to two decimal places |
| Remove a product | The removed item is absent and the subtotal includes only the remaining product |
| Cancel on Overview | Products reopens, both items remain in the cart and checkout can restart |

## How the tests work

Start with `test_two_items` in `test_cart.py`. It lists the two products
and checks that the subtotal is $39.98. The shared `review_order` function
adds the products, checks the cart and opens Checkout Overview.

- `pages.py` contains the actions and checks for Login, Products, Cart and Checkout.
- `conftest.py` sets the site URL, asks for credentials once and signs in before each test.
- `pytest.ini` enables terminal input so you can answer the prompts.

## Troubleshooting

- **No input prompt** — run pytest in an interactive terminal such as the VS Code terminal. Test collection alone does not prompt.
- **Browser executable missing** — run `python -m playwright install chromium` in the active environment.
- **Login or navigation timeout** — check that SauceDemo is reachable, then rerun the affected test with `--headed`.

When finished, run `deactivate`.
