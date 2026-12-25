import logging

from pages.login_page import LoginPage

logger = logging.getLogger(__name__)

VALID_EMAIL = "anatosiy.8@gmail.com"
VALID_PASSWORD = "Manuel12345$"

def test_login_success(driver):
    login_page = LoginPage(driver)

    login_page.open_login_form()
    logger.debug(f"Opened login form")

    login_page.fill_email(VALID_EMAIL)
    logger.debug(f"Fill the valid email")

    login_page.fill_password(VALID_PASSWORD)
    logger.debug(f"Fill the valid password")

    login_page.submit_login()
    logger.debug(f"Submit the login form")

    assert login_page.is_logged_in() is True