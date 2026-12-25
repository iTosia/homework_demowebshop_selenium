import logging

from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage

logger = logging.getLogger(__name__)

class RegistrationPage(BasePage):
    REGISTRATION_NAV_LINK = (By.CSS_SELECTOR, "[href='/register']")
    FIRST_NAME_INPUT = (By.CSS_SELECTOR, "input[name='FirstName']")
    LAST_NAME_INPUT = (By.CSS_SELECTOR, "input[name='LastName']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='Email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='Password']")
    CONFIRM_PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='ConfirmPassword']")
    REGISTER_BTN = (By.CSS_SELECTOR, "input[name='register-button']")
    REGISTRATION_SUCCESS_BTN = (By.CSS_SELECTOR, "input[value='Continue']")

    def open_registration_form(self):
        logger.info(f"Opening registration form")
        self.click(self.REGISTRATION_NAV_LINK)

    def fill_first_name(self, first_name):
        logger.info(f"Filling the registration form with first name {first_name}")
        self.fill(self.FIRST_NAME_INPUT, first_name)

    def fill_last_name(self, last_name):
        logger.info(f"Filling the registration form with last name {last_name}")
        self.fill(self.LAST_NAME_INPUT, last_name)

    def fill_email(self, email):
        logger.info(f"Filling the registration form with email {email}")
        self.fill(self.EMAIL_INPUT, email)

    def fill_password(self, password):
        logger.info(f"Filling the registration form with password {password}")
        self.fill(self.PASSWORD_INPUT, password)

    def fill_confirm_password(self, password):
        logger.info(f"Filling the registration form with confirm password {password}")
        self.fill(self.CONFIRM_PASSWORD_INPUT, password)

    def submit_registration(self):
        logger.info(f"Submitting registration form")
        self.click(self.REGISTER_BTN)

    def is_register(self):
        logger.info(f"Checking if the registration process is finished")
        try:
            WebDriverWait(self.driver, 5).until(
                expected_conditions.visibility_of_element_located(self.REGISTRATION_SUCCESS_BTN)
            )
            return True
        except TimeoutException:
            return False
