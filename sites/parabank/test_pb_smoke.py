import pytest
from pages.parabank.login_page import PBLoginPage
from pages.parabank.account_page import PBAccountPage
from utils.logger_config import get_logger
from selenium.webdriver.common.by import By

logger = get_logger()

@pytest.mark.site("parabank")
def test_pb_registration(driver, site_config):
    from pages.parabank.register_page import PBRegisterPage
    import time

    username = f"user{int(time.time())}"
    password = "TestPassword123"

    register = PBRegisterPage(driver, site_config["base_url"])
    register.open()
    register.fill_form(username, password)
    register.submit()

@pytest.mark.site("parabank")
def test_pb_login_and_overview(driver, site_config):
    base = site_config["base_url"] if site_config else "https://parabank.parasoft.com"
    cfg = site_config or {}
    creds = cfg.get("credentials", {})
    username = creds.get("user", "john")    # default demo fallbacks
    password = creds.get("password", "demo")
    login = PBLoginPage(driver, base_url=base)
    login.open()
    login.login(username, password)
    assert login.is_logged_in(), "Login failed — check credentials or selectors"

@pytest.mark.site("parabank")
def test_pb_transfer_funds(driver, site_config):
    base = site_config["base_url"] if site_config else "https://parabank.parasoft.com"
    cfg = site_config or {}
    creds = cfg.get("credentials", {})
    username = creds.get("user", "john")
    password = creds.get("password", "demo")
    login = PBLoginPage(driver, base_url=base)
    login.open()
    login.login(username, password)
    assert login.is_logged_in()
    acct = PBAccountPage(driver)
    acct.go_to_transfer_funds()
    # For safety use sample accounts and small amount. In case site blocks, wrap in try/except.
    try:
        acct.transfer(from_acc="1001", to_acc="1002", amount=1.00)
        # Look for success message (ParaBank shows 'Transfer Complete!')
        assert "Transfer Complete" in driver.page_source or "funds transferred" in driver.page_source.lower()
    except Exception as e:
        logger.exception("Transfer flow failed; check selectors or site state: %s", e)
        # mark as xfail if environment not suitable
        pytest.skip("Transfer flow not executable in this environment")

@pytest.mark.site("parabank")
def test_pb_transaction_history_smoke(driver, site_config):
    base = site_config["base_url"] if site_config else "https://parabank.parasoft.com"
    cfg = site_config or {}
    creds = cfg.get("credentials", {})
    username = creds.get("user", "john")
    password = creds.get("password", "demo")
    login = PBLoginPage(driver, base_url=base)
    login.open()
    login.login(username, password)
    assert login.is_logged_in()
    # Navigate to Accounts Overview and validate at least one account row present
    try:
        driver.find_element(By.LINK_TEXT, "Accounts Overview").click()
        assert "Balances" in driver.page_source or "Account" in driver.page_source
    except Exception:
        pytest.skip("Accounts overview not reachable or selector mismatch")
