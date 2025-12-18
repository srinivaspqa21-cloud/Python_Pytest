from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class FormPage:

    def __init__(self, driver):
        self.driver = driver

        # Locators
        self.add_product = (By.ID, "add-to-cart-sauce-labs-backpack")
        self.cart_icon = (By.CLASS_NAME, "shopping_cart_link")
        self.checkout_btn = (By.ID, "checkout")

        self.first_name = (By.ID, "first-name")
        self.last_name = (By.ID, "last-name")
        self.zip_code = (By.ID, "postal-code")
        self.continue_btn = (By.ID, "continue")

        self.finish_btn = (By.ID, "finish")
        self.success_msg = (By.CLASS_NAME, "complete-header")

    def fill_form(self, fname, lname, zipc):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.add_product)).click()
        wait.until(EC.visibility_of_element_located(self.cart_icon)).click()
        wait.until(EC.element_to_be_clickable(self.checkout_btn)).click()

    # Fill checkout form
        wait.until(EC.visibility_of_element_located(self.first_name)).send_keys(fname)
        self.driver.find_element(*self.last_name).send_keys(lname)
        self.driver.find_element(*self.zip_code).send_keys(zipc)

    # Continue
        self.driver.find_element(*self.continue_btn).click()

    def finish_order(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.finish_btn)
        ).click()

    def success_message(self):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.success_msg)
        ).text

        