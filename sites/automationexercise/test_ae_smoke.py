import pytest
import time
import random

from pages.automationexercise.home_page import AEHomePage
from pages.automationexercise.products_page import AEProductsPage
from pages.automationexercise.signup_full_page import AESignupFullPage
from pages.automationexercise.signup_page import AESignupPage

@pytest.mark.site("automationexercise")
class TestAutomationExercise:
    def test_ae_homepage_loads(self, driver, site_config):
        home = AEHomePage(driver, site_config["base_url"])
        home.open()

        assert "Automation Exercise" in driver.title or "Automation" in driver.page_source

    def test_ae_registration_smoke(self, driver, site_config):
        home = AEHomePage(driver, site_config["base_url"])
        home.open()

        home.go_to_signup()

        email = f"test{int(time.time())}_{random.randint(1000,9999)}@example.com"

        signup = AESignupPage(driver)
        signup.fill_signup_basic("Test User", email)

        full = AESignupFullPage(driver)
        full.select_title()
        full.set_password("TestPassword123")
        full.set_birth_date()
        full.fill_address_info()
        result = full.submit()
        # the amount of invoking  function is not ideal, since the only reason tests may break is because of random ad pop ups.
        # But it's the best we can do for now
        assert result is True

    def test_ae_products_search_smoke(self, driver, site_config):
        products = AEProductsPage(driver)
        products.open()
        products.search("Tshirt")
        results = products.get_search_results()

        assert results, "Search returned no products"

    def test_ae_add_to_cart_smoke(self, driver, site_config):
        products = AEProductsPage(driver)
        products.open()
        products.search("Tshirt")
        added = products.add_first_result_to_cart()

        assert added is True

        assert (
            "Cart" in driver.title
            or "Cart" in driver.page_source
            or "/view_cart" in driver.current_url
        )