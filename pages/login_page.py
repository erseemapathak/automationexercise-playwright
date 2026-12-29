class LoginPage:
    def __init__(self, page):
        self.page = page
        self.email = page.locator('[data-qa="login-email"]')
        self.password = page.locator('[data-qa="login-password"]')
        self.login_button = page.locator('[data-qa="login-button"]')
        self.error = page.get_by_text("Your email or password is incorrect!")

    def open(self):
        self.page.goto("/login")

    def login(self, email, password):
        self.email.fill(email)
        self.password.fill(password)
        self.login_button.click()