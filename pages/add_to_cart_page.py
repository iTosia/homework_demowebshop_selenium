import logging

from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage

logger = logging.getLogger(__name__)

class AddToCartPage(BasePage):

    # Локатор карточки конкретного товара в каталоге
    PRODUCT_ITEM_CARD = (By.CSS_SELECTOR, "[data-productid='31']")

    # Локатор ссылки с названием товара внутри карточки
    PRODUCT_TITLE_LINK = (By.CSS_SELECTOR, "h2.product-title a")

    # Локатор кнопки добавления товара в корзину
    ADD_TO_CART_BTN = (By.CSS_SELECTOR, "input[value='Add to cart']")

    # Локатор ссылки для перехода в корзину
    SHOPPING_CART_LINK = (By.CSS_SELECTOR, "[href='/cart']")

    # Локатор количества товаров в корзине в верхней части страницы
    SHOPPING_CART_QUANTITY = (By.CSS_SELECTOR, "#topcartlink .cart-qty")

    def get_original_product_name(self):
        logger.info(f"Getting original product name")

        # Находим карточку нужного товара
        product_card = self.find(self.PRODUCT_ITEM_CARD)

        # Внутри карточки находим ссылку с названием товара
        product_name = product_card.find_element(
            *self.PRODUCT_TITLE_LINK
        ).text

        # Возвращаем название товара, убрав лишние пробелы
        return product_name.strip()

    def open_add_to_cart_page(self):
        logger.info(f"Opening add-to-cart page")

        # Находим карточку товара
        product_card = self.find(self.PRODUCT_ITEM_CARD)

        # Кликаем по названию товара, чтобы открыть его страницу
        product_card.find_element(*self.PRODUCT_TITLE_LINK).click()

    def add_to_cart_item(self):
        logger.info(f"Clicking add to-cart button")

        # На странице товара нажимаем кнопку Add to cart
        self.click(self.ADD_TO_CART_BTN)

    def is_product_item_added(self):
        logger.info(f"Checking if product item is added")

        try:
            # Ожидаем, пока количество товаров в корзине изменится на "(1)"
            WebDriverWait(self.driver, 5).until(
                expected_conditions.text_to_be_present_in_element(
                    self.SHOPPING_CART_QUANTITY,
                    "(1)"
                )
            )

            # Если ожидание успешно завершилось, возвращаем True
            return True

        except TimeoutException:
            # Если за 5 секунд нужное значение не появилось, возвращаем False
            return False

    def open_shopping_cart_page(self):
        logger.info(f"Opening shopping cart page")

        # Переходим на страницу корзины
        self.click(self.SHOPPING_CART_LINK)