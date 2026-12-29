class SignupPage:
    def __init__(self, page):
        self.page = page

    def qa(self, name):
        return self.page.locator(f'[data-qa="{name}"]')

    def open(self):
        self.page.goto("/login")

    def start_signup(self, name, email):
        self.qa("signup-name").fill(name)
        self.qa("signup-email").fill(email)
        self.qa("signup-button").click()

    def fill_account_information(self, password):
        self.page.locator("#id_gender1").check()
        self.qa("password").fill(password)
        self.qa("days").select_option("10")
        self.qa("months").select_option("5")
        self.qa("years").select_option("1995")
        self.page.locator("#newsletter").check()
        self.page.locator("#optin").check()

        self.qa("first_name").fill("Test")
        self.qa("last_name").fill("User")
        self.qa("address").fill("1 Test Street")
        self.qa("address2").fill("Near Test Park")
        self.qa("country").select_option("India")
        self.qa("state").fill("Test State")
        self.qa("city").fill("Test City")
        self.qa("zipcode").fill("000000")
        self.qa("mobile_number").fill("0000000000")
        self.qa("create-account").click()

    def delete_account(self):
        self.page.get_by_role("link", name="Delete Account").click()