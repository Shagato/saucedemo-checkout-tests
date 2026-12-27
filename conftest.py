import os
import sys
from getpass import getpass

import pytest

from pages import LoginPage, ProductsPage


class DemoAccount:
    def __init__(self, username, password):
        self.username = username
        self.password = password


@pytest.fixture(scope="session")
def base_url():
    return "https://www.saucedemo.com"


@pytest.fixture(scope="session")
def account():
    # GitHub Actions has no keyboard input, so it supplies the demo login here.
    if not sys.stdin.isatty():
        username = os.getenv("SAUCE_DEMO_USERNAME")
        password = os.getenv("SAUCE_DEMO_PASSWORD")
        if not username or not password:
            pytest.exit(
                "Run pytest in an interactive terminal or set both SauceDemo environment variables.",
                returncode=1,
            )
        return DemoAccount(username, password)

    print("\nSauceDemo authentication required")
    print("Use the demo credentials listed at https://www.saucedemo.com/")
    username = input("Enter username: ").strip()
    while not username:
        username = input("Username is required. Enter username: ").strip()

    password = getpass("Enter password (hidden): ")
    while not password:
        password = getpass("Password is required. Enter password (hidden): ")
    print("Checking SauceDemo login...\n")
    return DemoAccount(username, password)


@pytest.fixture
def products(account, page):
    # Start each test with a fresh cart, even though the login stays the same.
    login = LoginPage(page)
    error = login.sign_in(account)
    if error:
        # Every test needs a valid login. Stop after the first rejection.
        pytest.exit(f"Login rejected. {error}", returncode=1)
    return ProductsPage(page)
