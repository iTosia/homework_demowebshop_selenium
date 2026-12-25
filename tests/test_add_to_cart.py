import logging
from pages.add_to_cart_page import AddToCartPage
from pages.shopping_cart_page import ShoppingCartPage

logger = logging.getLogger(__name__)

def test_add_to_cart(driver):

    # Создаём объект страницы добавления товара в корзину
    add_to_cart_page = AddToCartPage(driver)

    # Получаем оригинальное название товара из каталога для последующего сравнения с корзиной
    original_product_name = add_to_cart_page.get_original_product_name()
    logger.debug(f"Original product name: {original_product_name}")

    # Открываем страницу выбранного товара
    add_to_cart_page.open_add_to_cart_page()

    # Добавляем товар в корзину
    add_to_cart_page.add_to_cart_item()

    # Проверяем, что товар действительно добавился. Счётчик корзины должен отображать "(1)"
    assert add_to_cart_page.is_product_item_added()

    # Переходим на страницу корзины
    add_to_cart_page.open_shopping_cart_page()

    # Создаём объект страницы корзины
    shopping_cart_page = ShoppingCartPage(driver)

    # Получаем название товара из корзины, и сравниваем с оригинальным названием из каталога
    assert shopping_cart_page.is_product_in_cart(original_product_name)