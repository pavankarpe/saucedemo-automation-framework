# ============================================================
#  tests/test_login.py  –  Login Module Tests  (Tasks 2 & 6)
# ============================================================
import pytest
from pages.login_page     import LoginPage
from pages.inventory_page import InventoryPage
from utils.data import (
    VALID_USER, VALID_PASSWORD,
    USERS, PASSWORD,
    ERRORS, LOGIN_TEST_DATA,
    BASE_URL,
)


# ════════════════════════════════════════════════════════════
#  TC-L01  Valid Login
# ════════════════════════════════════════════════════════════
@pytest.mark.smoke
@pytest.mark.login
def test_valid_login_navigates_to_inventory(login_page: LoginPage):
    """
    GIVEN a valid username and password
    WHEN  the user submits the login form
    THEN  they are redirected to the inventory page
    """
    login_page.login(VALID_USER, VALID_PASSWORD)

    # Assert URL and page title
    inventory = InventoryPage(login_page.page)
    inventory.assert_on_inventory_page()


# ════════════════════════════════════════════════════════════
#  TC-L02  Invalid Login – wrong password
# ════════════════════════════════════════════════════════════
@pytest.mark.smoke
@pytest.mark.login
def test_invalid_login_shows_error(login_page: LoginPage):
    """
    GIVEN a valid username but wrong password
    WHEN  the user submits the form
    THEN  an error banner is displayed with the correct message
    AND   the user stays on the login page
    """
    login_page.login(VALID_USER, "wrong_password")

    assert login_page.is_error_displayed(), "Error banner should be visible"
    login_page.assert_error_message(ERRORS["wrong_password"])
    assert login_page.is_on_login_page(), "User should remain on login page"


# ════════════════════════════════════════════════════════════
#  TC-L03  Locked User Login
# ════════════════════════════════════════════════════════════
@pytest.mark.smoke
@pytest.mark.login
def test_locked_user_login_shows_error(login_page: LoginPage):
    """
    GIVEN the locked_out_user account
    WHEN  the user attempts to log in
    THEN  the locked-out error message is shown
    """
    login_page.login(USERS["locked"], PASSWORD)

    login_page.assert_error_message(ERRORS["locked"])


# ════════════════════════════════════════════════════════════
#  TC-L04  Empty credentials
# ════════════════════════════════════════════════════════════
@pytest.mark.regression
@pytest.mark.login
def test_empty_username_shows_error(login_page: LoginPage):
    """Username field is empty → 'Username is required' error."""
    login_page.login("", PASSWORD)
    login_page.assert_error_message(ERRORS["empty_username"])


@pytest.mark.regression
@pytest.mark.login
def test_empty_password_shows_error(login_page: LoginPage):
    """Password field is empty → 'Password is required' error."""
    login_page.login(VALID_USER, "")
    login_page.assert_error_message(ERRORS["empty_password"])


# ════════════════════════════════════════════════════════════
#  TC-L05  Error banner can be dismissed
# ════════════════════════════════════════════════════════════
@pytest.mark.regression
@pytest.mark.login
def test_error_banner_can_be_dismissed(login_page: LoginPage):
    """After an error the user can close the banner."""
    login_page.login(VALID_USER, "bad_pass")
    assert login_page.is_error_displayed()

    login_page.dismiss_error()
    assert not login_page.is_error_displayed(), "Error banner should be gone after dismiss"


# ════════════════════════════════════════════════════════════
#  TC-L06  Data-driven login  (Task 6)
# ════════════════════════════════════════════════════════════
@pytest.mark.regression
@pytest.mark.login
@pytest.mark.parametrize(
    "username, password, expected_result, description",
    LOGIN_TEST_DATA,
    ids=[row[3] for row in LOGIN_TEST_DATA],
)
def test_login_data_driven(
    login_page: LoginPage,
    username: str,
    password: str,
    expected_result: str,
    description: str,
):
    """
    Data-driven test: the same login flow runs for every row in
    LOGIN_TEST_DATA, covering success, locked, and error scenarios.
    """
    login_page.login(username, password)

    if expected_result == "success":
        # performance_glitch_user can take up to 20s to load
        login_page.page.wait_for_url("**/inventory.html", timeout=30_000)
        inventory = InventoryPage(login_page.page)
        inventory.assert_on_inventory_page(timeout=30_000)

    elif expected_result == "locked":
        login_page.assert_error_message(ERRORS["locked"])

    else:  # "error"
        assert login_page.is_error_displayed(), (
            f"[{description}] Expected an error banner but none appeared."
        )


# ════════════════════════════════════════════════════════════
#  TC-L07  Login page loads correctly
# ════════════════════════════════════════════════════════════
@pytest.mark.smoke
@pytest.mark.login
def test_login_page_elements_present(login_page: LoginPage):
    """All critical elements on the login page should be visible."""
    login_page.assert_login_page_loaded()