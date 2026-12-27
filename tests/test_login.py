import logging
from pages.login_page import LoginPage

logger = logging.getLogger(__name__)

def test_login_success(driver, credentials):
    email, password = credentials

    login_page = LoginPage(driver)

    login_page.open_login_form()
    logger.debug(f"Opened login form")

    login_page.fill_email(email)
    logger.debug(f"Fill the valid email")

    login_page.fill_password(password)
    logger.debug(f"Fill the valid password")

    login_page.submit_login()
    logger.debug(f"Submit the login form")

    assert login_page.is_logged_in() is True