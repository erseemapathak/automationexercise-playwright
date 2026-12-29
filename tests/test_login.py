from playwright.sync_api import expect
from pages.login_page import LoginPage

def test_invalid_login_shows_error(page):
    login = LoginPage(page)
    login.open()
    login.login("nobody@example.com", "wrong-password")
    expect(login.error).to_be_visible()