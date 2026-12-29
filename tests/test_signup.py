import time
from playwright.sync_api import expect
from pages.signup_page import SignupPage

def test_signup_new_user(page):
    signup = SignupPage(page)
    email = f"test{int(time.time())}@example.com"   # new email every run

    signup.open()
    signup.start_signup("Test User", email)
    signup.fill_account_information("Demo@12345")
    expect(signup.qa("account-created")).to_be_visible()

    signup.qa("continue-button").click()
    signup.delete_account()
    expect(signup.qa("account-deleted")).to_be_visible()
