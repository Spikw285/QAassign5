from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.action_chains import ActionChains

from utils.ui_helpers import wait_for_ready, retry_action
from utils.logger_config import get_logger

logger = get_logger()
class AEProductsPage:
    def __init__(self, driver, products_url="https://automationexercise.com/products",timeout=10):
        self.driver = driver
        self.products_url = products_url
        self.wait = WebDriverWait(driver, timeout)

    def open(self):
        self.driver.get(self.products_url)
        wait_for_ready(self.driver, timeout=10)

    def go_to_products(self):
        if "/products" not in self.driver.current_url:
            try:
                el = self.wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Products")))
                el.click()
                wait_for_ready(self.driver, timeout=8)
            except Exception:
                self.open()

    def ensure_search_available(self):
        try:
            self.wait.until(EC.presence_of_element_located((By.ID, "search_product")))
            return True
        except:
            return False

    def search(self, query):
        self.go_to_products()

        search_field = self.wait.until(
            EC.visibility_of_element_located((By.ID, "search_product"))
        )
        search_field.clear()
        search_field.send_keys(query)

        btn = self.wait.until(
            EC.element_to_be_clickable((By.ID, "submit_search"))
        )
        btn.click()

        self.wait.until(
            EC.text_to_be_present_in_element(
                (By.CSS_SELECTOR, ".features_items"),
                query
            )
        )

    def get_search_results(self):
        items = self.driver.find_elements(
            By.CSS_SELECTOR, ".features_items .single-products"
        )
        logger.info(f"Found {len(items)} search results")
        return items

    @retry_action(attempts=3, delay=1, backoff=2)
    def add_first_result_to_cart(self):
        items = self.get_search_results()
        if not items:
            raise NoSuchElementException("No search results found")

        first = items[0]

        ActionChains(self.driver).move_to_element(first).perform()

        add_btn = self.wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR,
                 ".product-overlay .add-to-cart")
            )
        )
        add_btn.click()
        try:
            close_btn = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#cartModal .close-modal")))
            close_btn.click()
        except Exception:
            pass

        return True
    def go_to_cart(self):
        cart_locator = (By.XPATH, "//a[contains(@href,'/view_cart') or contains(.,'Cart') or contains(.,'View Cart')]")
        self.wait.until(EC.element_to_be_clickable(cart_locator)).click()
        wait_for_ready(self.driver, timeout=6)
