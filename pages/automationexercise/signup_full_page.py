from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

class AESignupFullPage:

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def select_title(self, prefer="Mr"):
        try:
            if prefer == "Mr":
                self.wait.until(EC.element_to_be_clickable((By.ID, "id_gender1"))).click()
            else:
                self.wait.until(EC.element_to_be_clickable((By.ID, "id_gender2"))).click()
        except NoSuchElementException:
            pass

    def set_password(self, password):
        self.driver.find_element(By.ID, "password").send_keys(password)

    def set_birth_date(self, day="1", month="1", year="2000"):
        Select(self.driver.find_element(By.ID, "days")).select_by_value(day)
        Select(self.driver.find_element(By.ID, "months")).select_by_value(month)
        Select(self.driver.find_element(By.ID, "years")).select_by_value(year)

    def fill_address_info(self, first="Test", last="User"):
        self.wait.until(EC.presence_of_element_located((By.ID, "first_name"))).send_keys(first)
        self.driver.find_element(By.ID, "last_name").send_keys(last)
        self.driver.find_element(By.ID, "company").send_keys("TestCompany")
        self.driver.find_element(By.ID, "address1").send_keys("123 Test St")
        self.driver.find_element(By.ID, "address2").send_keys("Apt 1")
        Select(self.driver.find_element(By.ID, "country")).select_by_visible_text("United States")
        self.driver.find_element(By.ID, "state").send_keys("TestState")
        self.driver.find_element(By.ID, "city").send_keys("TestCity")
        self.driver.find_element(By.ID, "zipcode").send_keys("12345")
        self.driver.find_element(By.ID, "mobile_number").send_keys("1234567890")

    def submit(self):
        self.driver.find_element(By.CSS_SELECTOR, "button[data-qa='create-account']").click()
        try:
            self.wait.until(EC.presence_of_element_located(
                (By.XPATH, "//*[contains(., 'Account Created') or contains(., 'Account Created!') or contains(., 'account created')]")
            ), message="Account Created not found")
            return True
        except NoSuchElementException:
            try:
                err = self.driver.find_element(By.CSS_SELECTOR, ".error, .alert, .alert-danger")
                raise RuntimeError(f"Registration failed: {err.text}")
            except Exception:
                raise
