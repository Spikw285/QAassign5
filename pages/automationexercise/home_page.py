from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
# optionally, can include functions from ui_helper.py for closing popups that may appear
from utils.ui_helpers import wait_for_ready


class AEHomePage:
    def __init__(self, driver, base_url="https://automationexercise.com/", timeout=12):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(driver, timeout)

    def open(self):
        self.driver.get(self.base_url)
        wait_for_ready(self.driver, timeout=10)


    def go_to_signup(self):
        locator = (By.LINK_TEXT, "Signup / Login")
        self.wait.until(EC.element_to_be_clickable(locator)).click()
