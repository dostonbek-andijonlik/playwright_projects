import os
import pytest
from playwright.sync_api import Page, expect

# os.environ["PWDEBUG"] = "1"
test_data = [
        ("standard_user", "secret_sauce", "success"),
        ("locked_out_user", "secret_sauce", "error"),
        ("wrong_user", "wrong_pass", "error")
    ]

@pytest.mark.parametrize("username, password, expected_result", test_data )
def test_multiple_logins(page: Page, username, password, expected_result):
    page.goto("https://saucedemo.com/")

    page.locator("[data-test='username']").fill(username)
    page.locator("[data-test='password']").fill(password)
    page.get_by_role("button", name="Login").click()

    if expected_result == "success":
        expect(page.locator(".title")).to_have_text("Products")
    else:
        error_message = page.locator("[data-test='error']")
        expect(error_message).to_be_visible()