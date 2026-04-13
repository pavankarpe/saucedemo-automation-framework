# ============================================================
#  pages/base_page.py  –  Base class shared by all page objects
# ============================================================
from playwright.sync_api import Page, expect
import os


class BasePage:
    """
    Provides common helpers (navigation, waits, screenshots)
    that every page object inherits.
    """

    def __init__(self, page: Page) -> None:
        self.page = page

    # ── Navigation ───────────────────────────────────────
    def navigate(self, url: str) -> None:
        """Go to the given URL and wait until the network is idle."""
        self.page.goto(url, wait_until="networkidle")

    def get_current_url(self) -> str:
        return self.page.url

    # ── Generic element helpers ──────────────────────────
    def get_text(self, locator: str) -> str:
        return self.page.locator(locator).inner_text()

    def is_visible(self, locator: str) -> bool:
        return self.page.locator(locator).is_visible()

    def click(self, locator: str) -> None:
        self.page.locator(locator).click()

    def fill(self, locator: str, value: str) -> None:
        self.page.locator(locator).fill(value)

    # ── Waits ────────────────────────────────────────────
    def wait_for_url(self, url_pattern: str, timeout: int = 10_000) -> None:
        self.page.wait_for_url(url_pattern, timeout=timeout)

    def wait_for_selector(self, selector: str, timeout: int = 10_000) -> None:
        self.page.wait_for_selector(selector, timeout=timeout)

    # ── Screenshots (used on failure) ────────────────────
    def take_screenshot(self, name: str = "screenshot") -> bytes:
        os.makedirs("reports/screenshots", exist_ok=True)
        path = f"reports/screenshots/{name}.png"
        self.page.screenshot(path=path, full_page=True)
        return self.page.screenshot(full_page=True)
