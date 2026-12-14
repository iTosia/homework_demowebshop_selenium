from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from pages.base_page import BasePage

class LoginPage(BasePage):
    LOGIN_NAV_LINK = (By.CSS_SELECTOR, "[href='/login']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='Email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='Password']")
    LOGIN_INPUT = (By.CSS_SELECTOR, "input[value='Log in']")
    LOGOUT_NAV_LINK = (By.CSS_SELECTOR, "[href='/logout']")

    def open_login_form(self):
        self.click(self.LOGIN_NAV_LINK)

    def fill_email(self, email):
        self.fill(self.EMAIL_INPUT, email)

    def fill_password(self, password):
        self.fill(self.PASSWORD_INPUT, password)

    def submit_login(self):
        self.click(self.LOGIN_INPUT)

    def is_logged_in(self):
        try:
            WebDriverWait(self.driver, 5).until(
                expected_conditions.visibility_of_element_located(self.LOGOUT_NAV_LINK)
            )
            return True
        except TimeoutException:
            return False