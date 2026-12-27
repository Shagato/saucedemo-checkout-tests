from playwright.sync_api import expect


def product_row(page, name):
    # Several products have the same buttons. Find the product by name first.
    title = page.get_by_text(name, exact=True)
    return page.locator('[data-test="inventory-item"]').filter(has=title)


def check_items(page, prices):
    rows = page.locator('[data-test="inventory-item"]')
    # Checking the count also catches extra items in the order.
    expect(rows).to_have_count(len(prices))
    for name, price in prices.items():
        row = product_row(page, name)
        expect(row.locator('[data-test="item-quantity"]')).to_have_text("1")
        expect(row.locator('[data-test="inventory-item-price"]')).to_have_text(price)


class LoginPage:
    def __init__(self, page):
        self.page = page

    def sign_in(self, account):
        self.page.goto("/")
        self.page.get_by_placeholder("Username").fill(account.username)
        self.page.get_by_placeholder("Password").fill(account.password)
        self.page.get_by_role("button", name="Login", exact=True).click()

        products = self.page.get_by_text("Products", exact=True)
        error = self.page.locator('[data-test="error"]')
        # A rejected login shows an error instead of opening Products.
        expect(products.or_(error)).to_be_visible()
        if error.is_visible():
            return error.inner_text().strip()
        return None


class ProductsPage:
    def __init__(self, page):
        self.page = page
        self.cart = page.locator('[data-test="shopping-cart-link"]')

    def add(self, name):
        product = product_row(self.page, name)
        product.get_by_role("button", name="Add to cart", exact=True).click()
        expect(product.get_by_role("button", name="Remove", exact=True)).to_be_visible()

    def open_cart(self, count):
        expect(self.cart).to_have_text(str(count))
        self.cart.click()
        expect(self.page.get_by_text("Your Cart", exact=True)).to_be_visible()
        return CartPage(self.page)


class CartPage:
    def __init__(self, page):
        self.page = page

    def verify_items(self, prices):
        check_items(self.page, prices)

    def remove(self, name):
        row = product_row(self.page, name)
        row.get_by_role("button", name="Remove", exact=True).click()
        expect(row).to_have_count(0)

    def checkout(self):
        self.page.get_by_role("button", name="Checkout", exact=True).click()
        expect(self.page.get_by_text("Checkout: Your Information", exact=True)).to_be_visible()
        expect(self.page.get_by_placeholder("First Name")).to_be_editable()
        return CheckoutPage(self.page)


class CheckoutPage:
    def __init__(self, page):
        self.page = page

    def continue_to_overview(self, first, last, postal_code):
        self.page.get_by_placeholder("First Name").fill(first)
        self.page.get_by_placeholder("Last Name").fill(last)
        self.page.get_by_placeholder("Zip/Postal Code").fill(postal_code)
        self.page.get_by_role("button", name="Continue", exact=True).click()
        expect(self.page.get_by_text("Checkout: Overview", exact=True)).to_be_visible()

    def verify_order(self, prices):
        check_items(self.page, prices)
        expect(self.page.get_by_role("button", name="Finish", exact=True)).to_be_enabled()

    def item_total(self):
        item_total = self.page.locator('[data-test="subtotal-label"]')
        item_total.scroll_into_view_if_needed()
        return item_total.inner_text()

    def cancel_overview(self):
        self.page.get_by_role("button", name="Cancel", exact=True).click()
        expect(self.page.get_by_text("Products", exact=True)).to_be_visible()
        return ProductsPage(self.page)
