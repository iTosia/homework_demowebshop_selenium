import logging

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage

logger = logging.getLogger(__name__)

class ShoppingCartPage(BasePage):

    # Локатор строк таблицы с товарами в корзине
    CART_ROWS = (By.CSS_SELECTOR, "table.cart tbody tr")

    # Локатор названия товара внутри строки таблицы
    PRODUCT_NAME = (By.CSS_SELECTOR, "a.product-name")

    # Локатор checkbox для удаления товара
    REMOVE_CHECKBOX = (By.CSS_SELECTOR, "input[name='removefromcart']")

    # Локатор кнопки обновления корзины
    UPDATE_CART_BTN = (By.CSS_SELECTOR, "input[name='updatecart']")

    def get_cart_product_names(self):
        logger.info(f"Getting list of cart product names")

        # Получаем все строки таблицы с товарами в корзине
        rows = self.driver.find_elements(*self.CART_ROWS)

        # Создаём пустой список для хранения названий товаров
        product_names = []

        # Перебираем все строки таблицы
        for row in rows:

            # Ищем название товара внутри текущей строки
            product_elements = row.find_elements(*self.PRODUCT_NAME)

            # Проверяем, что в строке действительно найден товар
            if product_elements:

                # Получаем название товара и убираем лишние пробелы
                product_name = product_elements[0].text.strip()

                # Добавляем название в общий список
                product_names.append(product_name)

        # Возвращаем список всех названий товаров в корзине
        return product_names

    def is_product_in_cart(self, product_name):
        logger.info(f"Checking if the product '{product_name}' is in cart")

        # Получаем список товаров в корзине
        product_names = self.get_cart_product_names()

        # Проверяем, присутствует ли нужный товар в списке
        return product_name in product_names

    def remove_product_from_cart(self, product_name):
        logger.info(f"Removing the product '{product_name}' from cart")

        # Получаем все строки таблицы с товарами
        rows = self.driver.find_elements(*self.CART_ROWS)

        # Перебираем строки, чтобы найти нужный товар
        for row in rows:

            # Получаем название товара из текущей строки
            name = row.find_element(*self.PRODUCT_NAME).text.strip()

            # Сравниваем название с товаром, который необходимо удалить
            if name == product_name:

                # Находим checkbox удаления именно для этого товара
                checkbox = row.find_element(*self.REMOVE_CHECKBOX)

                # Проверяем, не отмечен ли checkbox уже. Если не отмечен, выполняем клик
                if not checkbox.is_selected():
                    checkbox.click()

                # Нажимаем кнопку обновления корзины, чтобы применить удаление товара
                self.click(self.UPDATE_CART_BTN)

                # Ожидаем, пока удалённый товар исчезнет из корзины
                WebDriverWait(self.driver, 5).until(
                    lambda driver: product_name not in self.get_cart_product_names()
                )

                # Завершаем метод после успешного удаления
                return

        # Если товар не найден, выбрасываем ошибку (защита от попытки удалить отсутствующий товар)
        raise AssertionError(
            f"Product '{product_name}' was not found in shopping cart"
        )