import time
import uuid
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException, NoSuchElementException

def wait_for_ready(driver, timeout=10):
    WebDriverWait(driver, timeout).until(
        lambda d: d.execute_script("return document.readyState") == "complete"
    )

def close_known_popups(driver, timeout=2):
    """Tries to close popup ads when available"""
    # This is quite a minimalistic list since it can grow way bigger than that and can be
    # taken as a different file instead. For now, it is as it is
    selectors = [
        "button.close", ".modal .close", ".fancybox-close", ".mfp-close", ".popup-close",
        ".newsletter-popup .close", ".ad-close", "#ad_close", ".cookie-accept", ".cookie-consent button"
    ]
    for sel in selectors:
        try:
            el = driver.find_element_by_css_selector(sel)
            for e in el:
                try:
                    if e.is_displayed():
                        e.click()
                        time.sleep(0.3)
                except TimeoutException:
                    pass
        except NoSuchElementException:
            pass

def unique_fname(base):
    return f"{base}_{uuid.uuid4().hex}.png"

def retry_action(attempts=5, delay=1, backoff=2):
    def deco(func):
        def wrapper(*args, **kwargs):
            last_exc = None
            cur_delay = delay
            for i in range(attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exc = e
                    time.sleep(cur_delay)
                    cur_delay *= backoff
            raise last_exc
        return wrapper
    return deco