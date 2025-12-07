import re
from playwright.sync_api import Page, expect


def test_add_to_cart(page: Page) -> None:
    page.goto("https://automationexercise.com/")
    page.get_by_role("link", name=" Products").click()
    page.get_by_role("link", name=" View Product").first.click()
    page.get_by_role("button", name=" Add to cart").click()
    expect(page.get_by_role("heading", name="Added!")).to_be_visible()
    page.screenshot(path="screenshots/cart_functionality/add_to_cart.png")

def test_cart_delete(page: Page) -> None:
    page.goto("https://automationexercise.com/")
    page.get_by_role("link", name=" Products").click()
    page.locator(".single-products").locator(".add-to-cart").first.click()
    page.get_by_role("link", name="View Cart").click()
    page.locator(".cart_quantity_delete").click()
    expect(page.get_by_text("Cart is empty!")).to_be_visible()
    page.screenshot(path="screenshots//cart_functionality/cart_empty.png")

def test_checkout(page: Page) -> None:
    page.goto("https://automationexercise.com/")
    page.get_by_role("link", name="Signup / Login").click()
    page.get_by_role("textbox", name="Email Address").nth(0).fill("user@testemail.com")
    page.get_by_placeholder("Password").fill("Test@1234")
    page.get_by_role("button", name="Login").click()
    page.get_by_role("link", name=" Products").click()
    page.get_by_role("link", name=" View Product").first.click()
    page.get_by_role("button", name=" Add to cart").click()
    expect(page.get_by_role("heading", name="Added!")).to_be_visible()
    page.get_by_role("link", name="View Cart").click()
    page.get_by_text("Proceed To Checkout").click()
    page.get_by_text("Place Order").click()
    page.locator("input[data-qa='name-on-card']").fill("Test User")
    page.locator("input[data-qa='card-number']").fill("4111111111111111")
    page.locator("input[data-qa='cvc']").fill("123")
    page.locator("input[data-qa='expiry-month']").fill("12")
    page.locator("input[data-qa='expiry-year']").fill("2025")
    page.get_by_text("Pay and Confirm Order").click()
    expect(page.get_by_text("ORDER PLACED!")).to_be_visible()
    page.screenshot(path="screenshots/cart_functionality/checkout_complete.png")
