# ============================================================
#  conftest.py  –  Shared Pytest fixtures
# ============================================================
import pytest
import os
from playwright.sync_api import sync_playwright, Browser, BrowserContext, Page

from pages.login_page      import LoginPage
from pages.inventory_page  import InventoryPage
from pages.cart_page       import CartPage
from utils.data            import BASE_URL, VALID_USER, VALID_PASSWORD


# ── Ensure reports directory exists ──────────────────────
os.makedirs("reports/screenshots", exist_ok=True)


# ════════════════════════════════════════════════════════════
#  Browser / Page fixtures  (Task 5)
# ════════════════════════════════════════════════════════════

@pytest.fixture(scope="session")
def browser_instance():
    """
    Session-scoped fixture: launch a single Chromium browser
    for the entire test run, then close it.
    """
    with sync_playwright() as pw:
        browser = pw.chromium.launch(
            headless=False,         # 👁️ show the browser window
            slow_mo=800,            # ⏱️ 800ms delay so you can see each action
        )
        yield browser
        browser.close()


@pytest.fixture(scope="function")
def context(browser_instance: Browser):
    """
    Function-scoped browser context → fresh cookies / storage per test.
    """
    ctx = browser_instance.new_context(
        base_url=BASE_URL,
        viewport={"width": 1280, "height": 720},
    )
    yield ctx
    ctx.close()


@pytest.fixture(scope="function")
def page(context: BrowserContext) -> Page:
    """Fresh page for every test function."""
    pg = context.new_page()
    yield pg
    pg.close()


# ════════════════════════════════════════════════════════════
#  Page-Object fixtures
# ════════════════════════════════════════════════════════════

@pytest.fixture
def login_page(page: Page) -> LoginPage:
    lp = LoginPage(page)
    lp.open()
    return lp


@pytest.fixture
def inventory_page(page: Page) -> InventoryPage:
    return InventoryPage(page)


@pytest.fixture
def cart_page(page: Page) -> CartPage:
    return CartPage(page)


# ════════════════════════════════════════════════════════════
#  Authenticated fixtures  (Task 5 – reusable login)
# ════════════════════════════════════════════════════════════

@pytest.fixture
def logged_in_inventory(page: Page) -> InventoryPage:
    """
    Navigate to login, sign in as standard_user, and return an
    InventoryPage already on the inventory screen.
    Reuse this fixture across any test that needs an authenticated session.
    """
    lp = LoginPage(page)
    lp.open().login(VALID_USER, VALID_PASSWORD)
    page.wait_for_url("**/inventory.html", timeout=30_000)
    return InventoryPage(page)


@pytest.fixture
def logged_in_cart(logged_in_inventory: InventoryPage) -> CartPage:
    """
    Extends logged_in_inventory: add the first product, then go to cart.
    Returns a CartPage ready for cart-level assertions.
    """
    logged_in_inventory.add_first_product()
    logged_in_inventory.go_to_cart()
    return CartPage(logged_in_inventory.page)


# ════════════════════════════════════════════════════════════
#  Screenshot-on-failure hook  (Task 7 / Task 8)
# ════════════════════════════════════════════════════════════

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report  = outcome.get_result()

    if report.when == "call" and report.failed:
        page_fixture: Page | None = item.funcargs.get("page")
        if page_fixture is not None:
            safe_name = item.nodeid.replace("::", "_").replace("/", "_")
            path = f"reports/screenshots/{safe_name}.png"
            try:
                page_fixture.screenshot(path=path, full_page=True)
                # Embed in HTML report
                if hasattr(item, "add_report_section"):
                    item.add_report_section(
                        "call",
                        "screenshot",
                        f'<img src="{path}" style="max-width:800px"/>',
                    )
            except Exception:
                pass