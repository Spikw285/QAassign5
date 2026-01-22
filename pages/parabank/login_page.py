from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class PBLoginPage:
    def __init__(self, driver, base_url="https://parabank.parasoft.com", timeout=10):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(driver, timeout)

    def open(self):
        self.driver.get(self.base_url)

    def login(self, username, password):
        # ParaBank login form usually has name attributes 'username' and 'password' and a login button
        user_loc = (By.NAME, "username")
        pass_loc = (By.NAME, "password")
        login_btn = (By.CSS_SELECTOR, "input[type='submit'][value='Log In'], input[value='Log In']")
        self.wait.until(EC.presence_of_element_located(user_loc)).clear()
        self.driver.find_element(*user_loc).send_keys(username)
        self.wait.until(EC.presence_of_element_located(pass_loc)).clear()
        self.driver.find_element(*pass_loc).send_keys(password)
        self.wait.until(EC.element_to_be_clickable(login_btn)).click()

    def is_logged_in(self):
        # After login, username appears in top panel (welcome message)
        try:
            self.wait.until(EC.presence_of_element_located((By.XPATH, "//h1[contains(., 'Accounts Overview') or contains(.,'Accounts')]")))
            return True
        except:
            return False
