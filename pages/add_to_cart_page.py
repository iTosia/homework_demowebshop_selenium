import logging
from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage

logger = logging.getLogger(__name__)

class AddToCartPage(BasePage):

    # Locator for a specific product card in the catalog
    PRODUCT_ITEM_CARD = (By.CSS_SELECTOR, "[data-productid='31']")

    # Locator for the link containing the product name within a product card
    PRODUCT_TITLE_LINK = (By.CSS_SELECTOR, "h2.product-title a")

    # Locator for the "add product to cart" button
    ADD_TO_CART_BTN = (By.CSS_SELECTOR, "input[value='Add to cart']")

    # Link locator for navigating to the cart
    SHOPPING_CART_LINK = (By.CSS_SELECTOR, "[href='/cart']")

    # Locator for the number of items in the cart at the top of the page
    SHOPPING_CART_QUANTITY = (By.CSS_SELECTOR, "#topcartlink .cart-qty")

    def get_original_product_name(self):
        logger.info(f"Getting original product name")

        # Locate the product page for the item you need
        product_card = self.find(self.PRODUCT_ITEM_CARD)

        # Inside the product card, we find a link containing the product name
        product_name = product_card.find_element(
            *self.PRODUCT_TITLE_LINK
        ).text

        # Return the product name, with extra spaces removed
        return product_name.strip()

    def open_add_to_cart_page(self):
        logger.info(f"Opening add-to-cart page")

        # Locate the product page
        product_card = self.find(self.PRODUCT_ITEM_CARD)

        # Click on the product name to open its page
        product_card.find_element(*self.PRODUCT_TITLE_LINK).click()

    def add_to_cart_item(self):
        logger.info(f"Clicking add to-cart button")

        # On the product page, click the "Add to cart" button
        self.click(self.ADD_TO_CART_BTN)

    def is_product_item_added(self):
        logger.info(f"Checking if product item is added")

        try:
            # Wait until the number of items in the cart changes to "(1)"
            WebDriverWait(self.driver, 5).until(
                expected_conditions.text_to_be_present_in_element(
                    self.SHOPPING_CART_QUANTITY,
                    "(1)"
                )
            )

            # If the wait completes successfully, we return True
            return True

        except TimeoutException:
            # If the required value has not appeared within 5 seconds, we return False
            return False

    def open_shopping_cart_page(self):
        logger.info(f"Opening shopping cart page")

        # Go to the cart page
        self.click(self.SHOPPING_CART_LINK)