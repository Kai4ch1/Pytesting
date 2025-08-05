from wsgiref.util import request_uri

from playwright.sync_api import Page, expect

def test_sauce_demo_login(page: Page):
    """
    Tests logging into the Sauce Demo e-commerce site with valid credentials.
    """
    print("\n--- Starting test_sauce_demo_login ---")

    page.goto("https://www.saucedemo.com/")
    print("Navigated to Sauce Demo login page.")

    expect(page).to_have_title("Swag Labs")
    print("Verified page title is 'Swag Labs'.")

    username_field = page.locator("#user-name") # Using ID for robustness
    username_field.fill("standard_user") # Use the provided test username
    print("Entered username: standard_user")

    password_field = page.locator("#password") # Using ID for robustness
    password_field.fill("secret_sauce") # Use the provided test password
    print("Entered password: secret_sauce")

    print(type(page.locator("#password")))
