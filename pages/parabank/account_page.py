from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class PBAccountPage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def go_to_transfer_funds(self):
        locator = (By.LINK_TEXT, "Transfer Funds")
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def transfer(self, from_acc, to_acc, amount):
        # selectors are usually 'fromAccountId', 'toAccountId', 'amount', submit button text 'Transfer'
        from_sel = (By.ID, "fromAccountId")
        to_sel = (By.ID, "toAccountId")
        amount_sel = (By.ID, "amount")
        submit = (By.CSS_SELECTOR, "input[value='Transfer']")
        self.wait.until(EC.presence_of_element_located(from_sel))
        self.driver.find_element(*from_sel).send_keys(from_acc)
        self.driver.find_element(*to_sel).send_keys(to_acc)
        self.driver.find_element(*amount_sel).clear()
        self.driver.find_element(*amount_sel).send_keys(str(amount))
        self.driver.find_element(*submit).click()

    def go_to_transaction_history(self):
        locator = (By.LINK_TEXT, "Bill Pay")
        # history link names vary; we'll try 'Account Services' or 'Transaction History' fallback
        try:
            self.wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Accounts Overview"))).click()
        except:
            pass
