import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage

logger = logging.getLogger(__name__)

class ShoppingCartPage(BasePage):

    # Locator for rows in the shopping cart product table
    CART_ROWS = (By.CSS_SELECTOR, "table.cart tbody tr")

    # Locator for a product name within a table row
    PRODUCT_NAME = (By.CSS_SELECTOR, "a.product-name")

    # Checkbox locator for deleting an item
    REMOVE_CHECKBOX = (By.CSS_SELECTOR, "input[name='removefromcart']")

    # Locator for the cart update button
    UPDATE_CART_BTN = (By.CSS_SELECTOR, "input[name='updatecart']")

    def get_cart_product_names(self):
        logger.info(f"Getting list of cart product names")

        # Retrieve all rows from the table containing items in the cart
        rows = self.driver.find_elements(*self.CART_ROWS)

        # We create an empty list to store product names
        product_names = []

        # Iterate through all rows of the table
        for row in rows:

            # Searching for the product name within the current string
            product_elements = row.find_elements(*self.PRODUCT_NAME)

            # We verify that an item has indeed been found in the string
            if product_elements:

                # Get the product name and remove extra spaces
                product_name = product_elements[0].text.strip()

                # Adding the name to the general list
                product_names.append(product_name)

        # Returns a list of all product names in the cart
        return product_names

    def is_product_in_cart(self, product_name):
        logger.info(f"Checking if the product '{product_name}' is in cart")

        # Get the list of items in the cart
        product_names = self.get_cart_product_names()

        # We check whether the required item is present in the list
        return product_name in product_names

    def remove_product_from_cart(self, product_name):
        logger.info(f"Removing the product '{product_name}' from cart")

        # Retrieve all rows from the products table
        rows = self.driver.find_elements(*self.CART_ROWS)

        # We iterate through the rows to find the desired product
        for row in rows:

            # Get the product name from the current row
            name = row.find_element(*self.PRODUCT_NAME).text.strip()

            # Comparing the name with the item that needs to be deleted
            if name == product_name:

                # We locate the deletion checkbox for this specific item
                checkbox = row.find_element(*self.REMOVE_CHECKBOX)

                # Check whether the checkbox is already selected. If it is not, perform a click
                if not checkbox.is_selected():
                    checkbox.click()

                # Click the "Update cart" button to apply the removal of the item
                self.click(self.UPDATE_CART_BTN)

                # Waiting for the removed item to disappear from the cart
                WebDriverWait(self.driver, 5).until(
                    lambda driver: product_name not in self.get_cart_product_names()
                )

                # Exiting the method after successful deletion
                return

        # If the product is not found, throw an error (a safeguard against attempts to delete a non-existent product)
        raise AssertionError(
            f"Product '{product_name}' was not found in shopping cart"
        )