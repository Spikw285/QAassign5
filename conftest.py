import pytest
import json
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from utils.logger_config import get_logger

logger = get_logger()

def pytest_addoption(parser):
    parser.addoption("--site", action="store", default="all",
                     help="Site to run: automationexercise|parabank|phptravels|cogmento|rahulshetty|all")
    parser.addoption("--browser", action="store", default="chrome",
                     help="Browser: chrome or firefox")
    parser.addoption("--headless", action="store_true", default=False,
                     help="Run browser in headless mode")

@pytest.fixture(scope="session")
def site_option(request):
    return request.config.getoption("--site")

@pytest.fixture(scope="session")
def browser_option(request):
    return request.config.getoption("--browser").lower()

@pytest.fixture(scope="session")
def headless_option(request):
    return request.config.getoption("--headless")

@pytest.fixture(scope="session")
def site_config(site_option):
    if site_option == "all":
        return None
    cfg_path = os.path.join("configs", f"{site_option}.json")
    if not os.path.exists(cfg_path):
        raise FileNotFoundError(f"Config for site '{site_option}' not found at {cfg_path}")
    with open(cfg_path, "r", encoding="utf-8") as f:
        cfg = json.load(f)
    return cfg

@pytest.fixture(scope="function")
def driver(request, browser_option, headless_option):
    logger.info(f"Starting WebDriver: browser={browser_option}, headless={headless_option}")
    if browser_option == "chrome":
        options = ChromeOptions()
        if headless_option:
            options.add_argument("--headless=new")
            options.add_argument("--window-size=1920,1080")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        service = ChromeService(ChromeDriverManager().install())
        drv = webdriver.Chrome(service=service, options=options)
    elif browser_option == "firefox":
        options = FirefoxOptions()
        if headless_option:
            options.add_argument("--headless")
            options.add_argument("--width=1920")
            options.add_argument("--height=1080")
        service = FirefoxService(GeckoDriverManager().install())
        drv = webdriver.Firefox(service=service, options=options)
    else:
        raise ValueError("Unsupported browser: choose 'chrome' or 'firefox'")

    drv.implicitly_wait(3)
    drv.maximize_window()
    yield drv
    logger.info("Quitting browser")
    drv.quit()

# pytest-html support and screenshot on failure
def pytest_configure(config):
    global pytest_html
    pytest_html = config.pluginmanager.getplugin('html')

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("driver", None)
        if driver:
            os.makedirs("reports/screenshots", exist_ok=True)
            fname = os.path.join("reports", "screenshots", f"{item.name}.png")
            try:
                driver.save_screenshot(fname)
            except Exception:
                logger.exception("Could not save screenshot")
            if 'pytest_html' in globals() and pytest_html:
                extra = getattr(rep, "extra", [])
                html = f'<div><img src="{fname}" alt="screenshot" style="max-width:1000px;" /></div>'
                extra.append(pytest_html.extras.html(html))
                rep.extra = extra
