from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class PBRegisterPage:

    def __init__(self, driver, base_url, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.base_url = base_url

    def open(self):
        self.driver.get(f"{self.base_url}/parabank/register.htm")

    def fill_form(self, username, password):
        fields = {
            "customer.firstName": "Test",
            "customer.lastName": "User",
            "customer.address.street": "123 Test St",
            "customer.address.city": "TestCity",
            "customer.address.state": "TestState",
            "customer.address.zipCode": "12345",
            "customer.phoneNumber": "1234567890",
            "customer.ssn": "123-45-6789",
            "customer.username": username,
            "customer.password": password,
            "repeatedPassword": password
        }

        for field_id, value in fields.items():
            self.driver.find_element(By.ID, field_id).send_keys(value)

    def submit(self):
        self.driver.find_element(By.CSS_SELECTOR, "input[type='submit'][value='Register']").click()
