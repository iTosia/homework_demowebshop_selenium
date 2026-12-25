import logging
from pages.add_to_cart_page import AddToCartPage
from pages.shopping_cart_page import ShoppingCartPage

logger = logging.getLogger(__name__)

def test_remove_from_cart(driver):

    # Arrange: подготовка товара

    # Создаём объект страницы товара
    add_to_cart_page = AddToCartPage(driver)

    # Получаем оригинальное название товара из каталога для поиска товара в корзине
    product_name = add_to_cart_page.get_original_product_name()
    logger.debug(f"Original product name: {product_name}")

    # Act: добавляем товар в корзину

    # Открываем страницу выбранного товара
    add_to_cart_page.open_add_to_cart_page()

    # Добавляем товар в корзину
    add_to_cart_page.add_to_cart_item()

    # Проверяем, что товар успешно добавлен
    assert add_to_cart_page.is_product_item_added()

    # Переходим на страницу корзины
    add_to_cart_page.open_shopping_cart_page()

    # Создаём объект страницы корзины
    shopping_cart_page = ShoppingCartPage(driver)

    # Precondition: проверяем наличие товара

    # Убеждаемся, что нужный товар действительно находится в корзине
    assert shopping_cart_page.is_product_in_cart(product_name)

    # Act: удаляем товар из корзины

    # Вызываем метод удаления нужного товара
    shopping_cart_page.remove_product_from_cart(product_name)

    # Assert: проверяем результат удаления

    # Проверяем, что удалённый товар больше не присутствует в корзине
    assert not shopping_cart_page.is_product_in_cart(product_name)