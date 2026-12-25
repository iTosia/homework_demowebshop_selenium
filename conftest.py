import pytest
from selenium import webdriver
import logging
from utils.logger_config import configure_logger

configure_logger()
logger = logging.getLogger(__name__)

@pytest.fixture
def driver():
    logger.info(f"Start driver")
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.maximize_window()
    driver.get("https://demowebshop.tricentis.com/")
    yield driver
    logger.info(f"End driver")

    driver.quit()