from pages.add_to_cart_page import AddToCartPage


def test_add_to_cart(driver):
    add_to_cart_page = AddToCartPage(driver)

    original_product_name = add_to_cart_page.get_original_product_name()

    add_to_cart_page.open_add_to_cart_page()
    add_to_cart_page.add_to_cart_item()
    add_to_cart_page.is_product_item_added()
    add_to_cart_page.open_shopping_cart_page()

    shopping_cart_product_name = add_to_cart_page.shopping_cart_product_name()

    assert shopping_cart_product_name == original_product_name