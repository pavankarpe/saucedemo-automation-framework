# ============================================================
#  pages/cart_page.py  –  Page Object for the Cart page
# ============================================================
import re
from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class CartPage(BasePage):
    """
    Encapsulates all locators and actions for:
      https://www.saucedemo.com/cart.html
    """

    URL = "https://www.saucedemo.com/cart.html"

    # ── Locators ─────────────────────────────────────────
    PAGE_TITLE        = ".title"
    CART_ITEMS        = ".cart_item"
    ITEM_NAME         = ".inventory_item_name"
    ITEM_PRICE        = ".inventory_item_price"
    REMOVE_BTN        = "button[data-test^='remove']"
    CONTINUE_SHOPPING = "[data-test='continue-shopping']"
    CHECKOUT_BTN      = "[data-test='checkout']"

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    def get_cart_item_names(self) -> list[str]:
        return self.page.locator(self.ITEM_NAME).all_inner_texts()

    def get_cart_item_count(self) -> int:
        return self.page.locator(self.CART_ITEMS).count()

    def remove_item_by_name(self, name: str) -> "CartPage":
        item = self.page.locator(self.CART_ITEMS).filter(has_text=name)
        item.locator(self.REMOVE_BTN).click()
        return self

    def continue_shopping(self) -> None:
        self.click(self.CONTINUE_SHOPPING)

    def proceed_to_checkout(self) -> None:
        self.click(self.CHECKOUT_BTN)

    # ── Assertions ────────────────────────────────────────
    def assert_on_cart_page(self) -> None:
        expect(self.page).to_have_url(re.compile(r".*cart\.html"))
        expect(self.page.locator(self.PAGE_TITLE)).to_have_text("Your Cart")

    def assert_item_in_cart(self, name: str) -> None:
        names = self.get_cart_item_names()
        assert name in names, f"'{name}' not found in cart. Cart contents: {names}"

    def assert_item_not_in_cart(self, name: str) -> None:
        names = self.get_cart_item_names()
        assert name not in names, f"'{name}' should not be in cart but was found."
