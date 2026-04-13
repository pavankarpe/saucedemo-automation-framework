# ============================================================
#  utils/data.py  –  Centralised test data for SauceDemo
# ============================================================

# ── Base URL ──────────────────────────────────────────────
BASE_URL = "https://www.saucedemo.com"

# ── Valid credentials ────────────────────────────────────
VALID_USER     = "standard_user"
VALID_PASSWORD = "secret_sauce"

# ── Known user accounts (provided by SauceDemo) ──────────
USERS = {
    "standard":      "standard_user",
    "locked":        "locked_out_user",
    "problem":       "problem_user",
    "performance":   "performance_glitch_user",
    "error":         "error_user",
    "visual":        "visual_user",
}

PASSWORD = "secret_sauce"   # same password for all accounts

# ── Data-driven login scenarios (Task 6) ─────────────────
LOGIN_TEST_DATA = [
    # (username,              password,        expected_result,  description)
    ("standard_user",         "secret_sauce",  "success",        "Valid credentials"),
    ("locked_out_user",       "secret_sauce",  "locked",         "Locked-out user"),
    ("",                      "",              "error",          "Empty credentials"),
    ("standard_user",         "wrong_pass",    "error",          "Wrong password"),
    ("nonexistent_user",      "secret_sauce",  "error",          "Unknown username"),
    ("performance_glitch_user","secret_sauce", "success",        "Performance-glitch user (slow)"),
]

# ── Expected error messages ───────────────────────────────
ERRORS = {
    "locked":           "Epic sadface: Sorry, this user has been locked out.",
    "wrong_password":   "Epic sadface: Username and password do not match any user in this service",
    "empty_username":   "Epic sadface: Username is required",
    "empty_password":   "Epic sadface: Password is required",
}

# ── Inventory / product constants ────────────────────────
INVENTORY_URL   = f"{BASE_URL}/inventory.html"
CART_URL        = f"{BASE_URL}/cart.html"
PRODUCT_NAMES   = [
    "Sauce Labs Backpack",
    "Sauce Labs Bike Light",
    "Sauce Labs Bolt T-Shirt",
    "Sauce Labs Fleece Jacket",
    "Sauce Labs Onesie",
    "Test.allTheThings() T-Shirt (Red)",
]

SORT_OPTIONS = {
    "az":    "az",
    "za":    "za",
    "lohi":  "lohi",
    "hilo":  "hilo",
}
