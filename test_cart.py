import pytest


def review_order(products, prices):
    for name in prices:
        products.add(name)

    cart = products.open_cart(len(prices))
    cart.verify_items(prices)

    checkout = cart.checkout()
    checkout.continue_to_overview("Mira", "Patel", "02108")
    checkout.verify_order(prices)
    return checkout


def test_one_item(products):
    prices = {"Sauce Labs Onesie": "$7.99"}
    checkout = review_order(products, prices)
    assert checkout.item_total() == "Item total: $7.99"


def test_two_items(products):
    prices = {
        "Sauce Labs Backpack": "$29.99",
        "Sauce Labs Bike Light": "$9.99",
    }
    checkout = review_order(products, prices)
    assert checkout.item_total() == "Item total: $39.98"


def test_three_items(products):
    prices = {
        "Sauce Labs Fleece Jacket": "$49.99",
        "Sauce Labs Bolt T-Shirt": "$15.99",
        "Sauce Labs Bike Light": "$9.99",
    }
    checkout = review_order(products, prices)
    assert checkout.item_total() == "Item total: $75.97"


def test_subtotal_precision(products):
    # Keep this order to reproduce the extra decimal places in BUG-002.
    prices = {
        "Sauce Labs Backpack": "$29.99",
        "Sauce Labs Bike Light": "$9.99",
        "Sauce Labs Bolt T-Shirt": "$15.99",
        "Sauce Labs Fleece Jacket": "$49.99",
    }
    checkout = review_order(products, prices)
    total = checkout.item_total()
    expected = "$105.96"
    actual = total.removeprefix("Item total: ")
    message = f"Expected: {expected} | Actual: {actual}"

    # Only this exact display error is expected. Any other wrong total must fail.
    if total == "Item total: $105.96000000000001":
        pytest.xfail(f"BUG-002 | {message}")
    assert total == f"Item total: {expected}", f"Checkout subtotal | {message}"


def test_removed_item_is_excluded_from_checkout(products):
    products.add("Sauce Labs Backpack")
    products.add("Sauce Labs Bike Light")
    cart = products.open_cart(2)
    cart.remove("Sauce Labs Backpack")
    remaining = {"Sauce Labs Bike Light": "$9.99"}
    cart.verify_items(remaining)

    checkout = cart.checkout()
    checkout.continue_to_overview("Alex", "Lee", "12345")
    checkout.verify_order(remaining)
    assert checkout.item_total() == "Item total: $9.99"


def test_cart_survives_checkout_cancellation(products):
    prices = {
        "Sauce Labs Bolt T-Shirt": "$15.99",
        "Sauce Labs Onesie": "$7.99",
    }
    checkout = review_order(products, prices)
    assert checkout.item_total() == "Item total: $23.98"

    products = checkout.cancel_overview()
    cart = products.open_cart(len(prices))
    cart.verify_items(prices)
    cart.checkout()
