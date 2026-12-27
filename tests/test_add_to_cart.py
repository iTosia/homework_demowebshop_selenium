import logging
from pages.add_to_cart_page import AddToCartPage
from pages.shopping_cart_page import ShoppingCartPage

logger = logging.getLogger(__name__)

def test_add_to_cart(driver):

    # We create an object for the page used to add a product to the cart
    add_to_cart_page = AddToCartPage(driver)

    # We retrieve the original product name from the catalog for subsequent comparison with the cart
    original_product_name = add_to_cart_page.get_original_product_name()
    logger.debug(f"Original product name: {original_product_name}")

    # Open the page for the selected product
    add_to_cart_page.open_add_to_cart_page()

    # Adding the item to the cart
    add_to_cart_page.add_to_cart_item()

    # Verify that the item has indeed been added. The cart counter should display "(1)"
    assert add_to_cart_page.is_product_item_added()

    # Go to the cart page
    add_to_cart_page.open_shopping_cart_page()

    # Create a cart page object
    shopping_cart_page = ShoppingCartPage(driver)

    # We retrieve the product name from the cart and compare it with the original name from the catalog
    assert shopping_cart_page.is_product_in_cart(original_product_name)