# ============================================================
#  pages/inventory_page.py  –  Page Object for Inventory page
# ============================================================
import re
from playwright.sync_api import Page, expect
from pages.base_page import BasePage
from utils.data import INVENTORY_URL


class InventoryPage(BasePage):
    """
    Encapsulates all locators and actions for:
      https://www.saucedemo.com/inventory.html
    """

    URL = INVENTORY_URL

    # ── Locators ─────────────────────────────────────────
    PAGE_TITLE         = ".title"
    INVENTORY_LIST     = ".inventory_list"
    INVENTORY_ITEMS    = ".inventory_item"
    ITEM_NAME          = ".inventory_item_name"
    ITEM_PRICE         = ".inventory_item_price"
    ADD_TO_CART_BTN    = "button[data-test^='add-to-cart']"
    REMOVE_BTN         = "button[data-test^='remove']"
    CART_BADGE         = ".shopping_cart_badge"
    CART_LINK          = ".shopping_cart_link"
    SORT_DROPDOWN      = "[data-test='product-sort-container']"
    BURGER_MENU        = "#react-burger-menu-btn"
    LOGOUT_LINK        = "#logout_sidebar_link"
    ITEM_DESCRIPTION   = ".inventory_item_desc"

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    # ── Navigators ───────────────────────────────────────
    def open(self) -> "InventoryPage":
        self.navigate(self.URL)
        return self

    def go_to_cart(self) -> None:
        self.click(self.CART_LINK)
        self.page.wait_for_url("**/cart.html")

    # ── Product helpers ───────────────────────────────────
    def get_all_product_names(self) -> list[str]:
        """Return a list of every product name currently displayed."""
        return self.page.locator(self.ITEM_NAME).all_inner_texts()

    def get_product_count(self) -> int:
        return self.page.locator(self.INVENTORY_ITEMS).count()

    def get_all_prices(self) -> list[float]:
        raw = self.page.locator(self.ITEM_PRICE).all_inner_texts()
        return [float(p.replace("$", "")) for p in raw]

    # ── Cart actions ──────────────────────────────────────
    def add_product_to_cart_by_name(self, product_name: str) -> "InventoryPage":
        """
        Find the inventory item that matches *product_name* and click
        its 'Add to cart' button.
        """
        item = self.page.locator(self.INVENTORY_ITEMS).filter(
            has_text=product_name
        )
        item.locator(self.ADD_TO_CART_BTN).click()
        return self

    def remove_product_from_cart_by_name(self, product_name: str) -> "InventoryPage":
        item = self.page.locator(self.INVENTORY_ITEMS).filter(
            has_text=product_name
        )
        item.locator(self.REMOVE_BTN).click()
        return self

    def add_first_product(self) -> str:
        """Add the first product and return its name."""
        first_item = self.page.locator(self.INVENTORY_ITEMS).first
        name = first_item.locator(self.ITEM_NAME).inner_text()
        first_item.locator(self.ADD_TO_CART_BTN).click()
        return name

    def add_multiple_products(self, count: int = 2) -> list[str]:
        """Add *count* products to the cart and return their names."""
        names: list[str] = []
        items = self.page.locator(self.INVENTORY_ITEMS).all()
        for item in items[:count]:
            name = item.locator(self.ITEM_NAME).inner_text()
            item.locator(self.ADD_TO_CART_BTN).click()
            names.append(name)
        return names

    # ── Cart badge ────────────────────────────────────────
    def get_cart_count(self) -> int:
        """Return the cart badge number; 0 if badge is not visible."""
        if self.is_visible(self.CART_BADGE):
            return int(self.get_text(self.CART_BADGE))
        return 0

    def is_cart_badge_visible(self) -> bool:
        return self.is_visible(self.CART_BADGE)

    # ── Sorting ───────────────────────────────────────────
    def sort_products(self, option: str) -> "InventoryPage":
        """
        Sort products. *option* should be one of:
          'az', 'za', 'lohi', 'hilo'
        """
        self.page.locator(self.SORT_DROPDOWN).select_option(option)
        return self

    # ── Logout ────────────────────────────────────────────
    def logout(self) -> None:
        self.click(self.BURGER_MENU)
        self.page.wait_for_selector(self.LOGOUT_LINK, state="visible")
        self.click(self.LOGOUT_LINK)
        self.page.wait_for_url(f"**/{{}}")

    # ── Assertions ────────────────────────────────────────
    def assert_on_inventory_page(self, timeout: int = 15_000) -> None:
        expect(self.page).to_have_url(re.compile(r".*inventory\.html"), timeout=timeout)
        expect(self.page.locator(self.PAGE_TITLE)).to_have_text("Products")

    def assert_products_displayed(self) -> None:
        expect(self.page.locator(self.INVENTORY_LIST)).to_be_visible()
        assert self.get_product_count() > 0, "No products found on inventory page"

    def assert_cart_count(self, expected: int) -> None:
        if expected == 0:
            expect(self.page.locator(self.CART_BADGE)).not_to_be_visible()
        else:
            expect(self.page.locator(self.CART_BADGE)).to_have_text(str(expected))
