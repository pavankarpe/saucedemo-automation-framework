# ============================================================
#  tests/test_inventory.py  –  Inventory Page Tests  (Task 4)
# ============================================================
import pytest
from pages.inventory_page import InventoryPage
from pages.cart_page      import CartPage
from utils.data           import PRODUCT_NAMES, SORT_OPTIONS


# ════════════════════════════════════════════════════════════
#  TC-I01  Products are displayed
# ════════════════════════════════════════════════════════════
@pytest.mark.smoke
@pytest.mark.inventory
def test_inventory_page_displays_products(logged_in_inventory: InventoryPage):
    """
    GIVEN an authenticated user on the inventory page
    THEN  at least one product is visible
    AND   all 6 expected product names are present
    """
    logged_in_inventory.assert_on_inventory_page()
    logged_in_inventory.assert_products_displayed()

    displayed = logged_in_inventory.get_all_product_names()
    assert len(displayed) == 6, f"Expected 6 products, got {len(displayed)}"
    for name in PRODUCT_NAMES:
        assert name in displayed, f"'{name}' missing from inventory"


# ════════════════════════════════════════════════════════════
#  TC-I02  Add a product to cart – badge count updates
# ════════════════════════════════════════════════════════════
@pytest.mark.smoke
@pytest.mark.inventory
def test_add_product_to_cart_updates_badge(logged_in_inventory: InventoryPage):
    """
    GIVEN the inventory page
    WHEN  a product is added to the cart
    THEN  the cart badge shows '1'
    """
    assert logged_in_inventory.get_cart_count() == 0

    logged_in_inventory.add_product_to_cart_by_name("Sauce Labs Backpack")
    logged_in_inventory.assert_cart_count(1)


# ════════════════════════════════════════════════════════════
#  TC-I03  Remove product from cart – badge count decreases
# ════════════════════════════════════════════════════════════
@pytest.mark.smoke
@pytest.mark.inventory
def test_remove_product_from_cart_updates_badge(logged_in_inventory: InventoryPage):
    """
    GIVEN a product already in the cart
    WHEN  it is removed from the inventory page
    THEN  the cart badge disappears (count = 0)
    """
    logged_in_inventory.add_product_to_cart_by_name("Sauce Labs Backpack")
    logged_in_inventory.assert_cart_count(1)

    logged_in_inventory.remove_product_from_cart_by_name("Sauce Labs Backpack")
    logged_in_inventory.assert_cart_count(0)


# ════════════════════════════════════════════════════════════
#  TC-I04  Add multiple products – badge shows correct count
# ════════════════════════════════════════════════════════════
@pytest.mark.regression
@pytest.mark.inventory
def test_add_multiple_products_updates_badge(logged_in_inventory: InventoryPage):
    """
    GIVEN the inventory page
    WHEN  three products are added
    THEN  the cart badge shows '3'
    """
    names = logged_in_inventory.add_multiple_products(count=3)
    logged_in_inventory.assert_cart_count(3)
    assert len(names) == 3


# ════════════════════════════════════════════════════════════
#  TC-I05  Product appears in cart after add
# ════════════════════════════════════════════════════════════
@pytest.mark.smoke
@pytest.mark.inventory
def test_added_product_visible_in_cart(logged_in_inventory: InventoryPage):
    """
    GIVEN a product added to the cart from the inventory page
    WHEN  the user navigates to the cart
    THEN  the same product is listed in the cart
    """
    product = "Sauce Labs Bike Light"
    logged_in_inventory.add_product_to_cart_by_name(product)
    logged_in_inventory.go_to_cart()

    cart = CartPage(logged_in_inventory.page)
    cart.assert_on_cart_page()
    cart.assert_item_in_cart(product)


# ════════════════════════════════════════════════════════════
#  TC-I06  Remove product from cart page
# ════════════════════════════════════════════════════════════
@pytest.mark.regression
@pytest.mark.inventory
def test_remove_product_from_cart_page(logged_in_cart: CartPage):
    """
    GIVEN a cart with one item (via logged_in_cart fixture)
    WHEN  the item is removed from the cart page
    THEN  the cart becomes empty
    """
    items_before = logged_in_cart.get_cart_item_count()
    assert items_before == 1

    names = logged_in_cart.get_cart_item_names()
    logged_in_cart.remove_item_by_name(names[0])

    assert logged_in_cart.get_cart_item_count() == 0


# ════════════════════════════════════════════════════════════
#  TC-I07  Sorting A→Z (default order check)
# ════════════════════════════════════════════════════════════
@pytest.mark.regression
@pytest.mark.inventory
def test_sort_products_a_to_z(logged_in_inventory: InventoryPage):
    """After selecting A→Z, product names should be in ascending order."""
    logged_in_inventory.sort_products(SORT_OPTIONS["az"])
    names = logged_in_inventory.get_all_product_names()
    assert names == sorted(names), f"Products not sorted A→Z: {names}"


# ════════════════════════════════════════════════════════════
#  TC-I08  Sorting Z→A
# ════════════════════════════════════════════════════════════
@pytest.mark.regression
@pytest.mark.inventory
def test_sort_products_z_to_a(logged_in_inventory: InventoryPage):
    """After selecting Z→A, product names should be in descending order."""
    logged_in_inventory.sort_products(SORT_OPTIONS["za"])
    names = logged_in_inventory.get_all_product_names()
    assert names == sorted(names, reverse=True), f"Products not sorted Z→A: {names}"


# ════════════════════════════════════════════════════════════
#  TC-I09  Sorting price Low→High
# ════════════════════════════════════════════════════════════
@pytest.mark.regression
@pytest.mark.inventory
def test_sort_products_price_low_to_high(logged_in_inventory: InventoryPage):
    """Prices should be in ascending order after Low→High sort."""
    logged_in_inventory.sort_products(SORT_OPTIONS["lohi"])
    prices = logged_in_inventory.get_all_prices()
    assert prices == sorted(prices), f"Prices not Low→High: {prices}"


# ════════════════════════════════════════════════════════════
#  TC-I10  Parametrize: add each product individually
# ════════════════════════════════════════════════════════════
@pytest.mark.regression
@pytest.mark.inventory
@pytest.mark.parametrize("product_name", PRODUCT_NAMES)
def test_each_product_can_be_added_to_cart(
    logged_in_inventory: InventoryPage, product_name: str
):
    """
    Parametrized: each of the 6 products can independently be
    added to the cart and reflected in the badge.
    """
    logged_in_inventory.add_product_to_cart_by_name(product_name)
    assert logged_in_inventory.get_cart_count() >= 1, (
        f"Cart badge did not update after adding '{product_name}'"
    )
