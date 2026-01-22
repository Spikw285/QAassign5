from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class AESignupPage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def fill_signup_basic(self, name, email):
        name_loc = (By.NAME, "name")
        email_loc = (By.CSS_SELECTOR, "input[data-qa='signup-email']")
        self.wait.until(EC.presence_of_element_located(name_loc)).send_keys(name)
        self.wait.until(EC.presence_of_element_located(email_loc)).send_keys(email)
        btn = self.driver.find_element(By.CSS_SELECTOR, "button[data-qa='signup-button'], button#signup")
        btn.click()