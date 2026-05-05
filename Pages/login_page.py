from playwright.sync_api import Page, expect


class LoginPage:
    """
    Page Object for https://the-internet.herokuapp.com/login

    Keeps all locator knowledge here so tests stay readable and
    locator changes are a one-line fix.
    """

    URL = "/login"

    # ── Success / failure messages the page actually renders ───────────────────
    MSG_SUCCESS = "secure area"
    MSG_BAD_USER = "Your username is invalid"
    MSG_BAD_PASS = "Your password is invalid"

    def __init__(self, page: Page):
        self.page = page
        self.username_input = page.get_by_label("Username")
        self.password_input = page.get_by_label("Password")
        self.login_button = page.get_by_role("button", name="Login")
        self.flash_message = page.locator("#flash")

    def open(self):
        self.page.goto(self.URL)
        return self  # allow chaining:  LoginPage(page).open().login(...)

    def login(self, username: str, password: str):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
        return self

    def expect_message(self, text: str):
        """Assert the flash banner contains *text* (case-sensitive substring)."""
        expect(self.flash_message).to_contain_text(text)
