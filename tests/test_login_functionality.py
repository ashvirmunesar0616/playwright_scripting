import re
import time
from playwright.sync_api import Page, expect

def test_register_new_user(page: Page) -> None:

    timestamp = int(time.time())
    unique_email = f"user{timestamp}@testemail.com"

    page.goto("https://automationexercise.com/")
    page.get_by_role("link", name="Signup / Login").click()
    page.get_by_placeholder("Name").fill("testuser")
    page.get_by_role("textbox", name="Email Address").nth(1).fill(unique_email)
    page.get_by_role("button", name="Signup").click()
    expect(page.get_by_text("ENTER ACCOUNT INFORMATION")).to_be_visible()
    page.get_by_role("radio", name="Mr.").check()
    page.locator("input[data-qa='password']").fill("Test@1234")
    page.locator("select[data-qa='days']").select_option("10")
    page.locator("select[data-qa='months']").select_option("May")
    page.locator("select[data-qa='years']").select_option("1990")
    page.locator("input[data-qa='first_name']").fill("Test")
    page.locator("input[data-qa='last_name']").fill("User")
    page.locator("input[data-qa='company']").fill("TestCompany")
    page.locator("input[data-qa='address']").fill("123 Test St")
    page.locator("input[data-qa='address2']").fill("Suite 100")
    page.locator("select[data-qa='country']").select_option("Canada")
    page.locator("input[data-qa='state']").fill("TestState")
    page.locator("input[data-qa='city']").fill("TestCity")
    page.locator("input[data-qa='zipcode']").fill("12345")
    page.locator("input[data-qa='mobile_number']").fill("+1234567890")
    page.get_by_role("button", name="Create Account").click()
    expect(page.get_by_text("ACCOUNT CREATED!")).to_be_visible()
    page.screenshot(path="screenshots/login_functionality/register_new_user.png")

def test_login_existing_user(page: Page) -> None:
    page.goto("https://automationexercise.com/")
    page.get_by_role("link", name="Signup / Login").click()
    page.get_by_role("textbox", name="Email Address").nth(0).fill("user@testemail.com")
    page.get_by_placeholder("Password").fill("Test@1234")
    page.get_by_role("button", name="Login").click()    
    expect(page.get_by_text("Logged in as")).to_be_visible()
    page.screenshot(path="screenshots/login_functionality/login_existing_user.png")