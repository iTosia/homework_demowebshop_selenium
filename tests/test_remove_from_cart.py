import logging
from pages.add_to_cart_page import AddToCartPage
from pages.shopping_cart_page import ShoppingCartPage

logger = logging.getLogger(__name__)

def test_remove_from_cart(driver):

    # Arrange: product preparation

    # Create a product page object
    add_to_cart_page = AddToCartPage(driver)

    # Retrieve the original product name from the catalog to search for the item in the cart
    product_name = add_to_cart_page.get_original_product_name()
    logger.debug(f"Original product name: {product_name}")

    # Act: add the item to the cart

    # Open the page for the selected product
    add_to_cart_page.open_add_to_cart_page()

    # Adding the item to the cart
    add_to_cart_page.add_to_cart_item()

    # Verify that the item has been successfully added
    assert add_to_cart_page.is_product_item_added()

    # Go to the cart page
    add_to_cart_page.open_shopping_cart_page()

    # Create a cart page object
    shopping_cart_page = ShoppingCartPage(driver)

    # Precondition: checking product availability

    # We verify that the desired item is indeed in the cart
    assert shopping_cart_page.is_product_in_cart(product_name)

    # Act: removing an item from the cart

    # We call the method to delete the required product
    shopping_cart_page.remove_product_from_cart(product_name)

    # Assert: checking the result of the deletion

    # Verify that the removed item is no longer present in the cart
    assert not shopping_cart_page.is_product_in_cart(product_name)