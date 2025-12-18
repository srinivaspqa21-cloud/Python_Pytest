from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver, timeout=15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url):
        self.driver.get(url)

    def wait_for_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_for_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def wait_for_presence(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def click(self, locator):
        self.wait_for_clickable(locator).click()

    def type(self, locator, text, clear=True):
        el = self.wait_for_visible(locator)
        if clear:
            el.clear()
        el.send_keys(text)

    def get_text(self, locator):
        return self.wait_for_visible(locator).text

    def is_present(self, locator):
        try:
            self.wait_for_presence(locator)
            return True
        except Exception:
            return False
