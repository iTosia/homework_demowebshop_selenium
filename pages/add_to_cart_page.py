from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from pages.base_page import BasePage

class AddToCartPage(BasePage):
    PRODUCT_ITEM_CARD = (By.CSS_SELECTOR, "[data-productid='31']")
    PRODUCT_TITLE_LINK = (By.CSS_SELECTOR, "h2.product-title a")
    ADD_TO_CART_BTN = (By.CSS_SELECTOR, "input[value='Add to cart']")
    SHOPPING_CART_LINK = (By.CSS_SELECTOR, "[href='/cart']")
    SHOPPING_CART_PRODUCT_NAME = (By.CSS_SELECTOR, ".order-summary-content .product .product-name")
    SHOPPING_CART_QUANTITY = (By.CSS_SELECTOR, "#topcartlink .cart-qty")

    def get_original_product_name(self):
        product_card = self.driver.find_element(*self.PRODUCT_ITEM_CARD)
        product_name = product_card.find_element(*self.PRODUCT_TITLE_LINK).text
        return product_name.strip()

    def shopping_cart_product_name(self):
        product_name = self.driver.find_element(*self.SHOPPING_CART_PRODUCT_NAME).text
        return product_name.strip()

    def open_add_to_cart_page(self):
        self.click(self.PRODUCT_ITEM_CARD)

    def add_to_cart_item(self):
        self.click(self.ADD_TO_CART_BTN)

    def is_product_item_added(self):
        try:
            WebDriverWait(self.driver, 5).until(
                expected_conditions.text_to_be_present_in_element(
                    self.SHOPPING_CART_QUANTITY, "(1)"
                )
            )
            return True
        except TimeoutException:
            return False

    def open_shopping_cart_page(self):
        self.click(self.SHOPPING_CART_LINK)

