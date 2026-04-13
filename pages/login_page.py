# ============================================================
#  pages/login_page.py  –  Page Object for the Login screen
# ============================================================
from playwright.sync_api import Page, expect
from pages.base_page import BasePage
from utils.data import BASE_URL


class LoginPage(BasePage):
    """
    Encapsulates all locators and actions for:
      https://www.saucedemo.com/
    """

    URL = BASE_URL

    # ── Locators ─────────────────────────────────────────
    USERNAME_INPUT   = "#user-name"
    PASSWORD_INPUT   = "#password"
    LOGIN_BUTTON     = "#login-button"
    ERROR_MESSAGE    = "[data-test='error']"
    ERROR_CLOSE_BTN  = ".error-button"
    LOGIN_LOGO       = ".login_logo"
    BOT_COLUMN       = ".bot_column"

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    # ── Actions ───────────────────────────────────────────
    def open(self) -> "LoginPage":
        """Navigate to the login page."""
        self.navigate(self.URL)
        return self

    def enter_username(self, username: str) -> "LoginPage":
        """Type the given username into the username field."""
        self.fill(self.USERNAME_INPUT, username)
        return self

    def enter_password(self, password: str) -> "LoginPage":
        """Type the given password into the password field."""
        self.fill(self.PASSWORD_INPUT, password)
        return self

    def click_login(self) -> "LoginPage":
        """Click the Login button."""
        self.click(self.LOGIN_BUTTON)
        return self

    def login(self, username: str, password: str) -> "LoginPage":
        """One-step helper: fill credentials and submit."""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
        return self

    def dismiss_error(self) -> "LoginPage":
        """Close the error banner if it is visible."""
        if self.is_visible(self.ERROR_CLOSE_BTN):
            self.click(self.ERROR_CLOSE_BTN)
        return self

    # ── Getters ───────────────────────────────────────────
    def get_error_message(self) -> str:
        """Return the text of the error banner."""
        self.wait_for_selector(self.ERROR_MESSAGE)
        return self.get_text(self.ERROR_MESSAGE)

    def is_error_displayed(self) -> bool:
        return self.is_visible(self.ERROR_MESSAGE)

    def is_on_login_page(self) -> bool:
        return self.is_visible(self.LOGIN_LOGO)

    # ── Assertions ────────────────────────────────────────
    def assert_error_message(self, expected: str) -> None:
        locator = self.page.locator(self.ERROR_MESSAGE)
        expect(locator).to_be_visible()
        expect(locator).to_contain_text(expected)

    def assert_login_page_loaded(self) -> None:
        expect(self.page.locator(self.LOGIN_LOGO)).to_be_visible()
        expect(self.page.locator(self.LOGIN_BUTTON)).to_be_visible()
