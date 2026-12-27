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
    if not sys.stdin.isatty():
        username = os.getenv("SAUCE_DEMO_USERNAME")
        password = os.getenv("SAUCE_DEMO_PASSWORD")
        if not username or not password:
            pytest.exit(
                "Run pytest in an interactive terminal or set both SauceDemo environment variables.",
                returncode=1,
            )
        return DemoAccount(username, password)

    # Ask once for the whole run when a terminal is available.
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
    # Reuse the credentials, but sign in on a fresh page for every test.
    login = LoginPage(page)
    error = login.sign_in(account)
    if error:
        pytest.exit(f"Login rejected. {error}", returncode=1)
    return ProductsPage(page)
