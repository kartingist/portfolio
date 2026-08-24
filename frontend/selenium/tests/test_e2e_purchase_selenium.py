import allure
import pytest
from frontend.selenium.pages.saucedemo_pages import (
    SeleniumLoginPage,
    SeleniumInventoryPage,
    SeleniumCartPage,
    SeleniumCheckoutPage
)

@allure.epic("Фронтенд UI (Selenium 4)")
@allure.feature("E2E Оформление заказа (E-Commerce)")
class TestE2EPurchaseSeleniumSuite:

    @allure.story("Полный цикл покупки")
    @allure.title("Selenium: Сквозной E2E заказ товаров с проверкой финансовых расчетов и завершения")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.ui
    @pytest.mark.selenium
    @pytest.mark.smoke
    def test_selenium_complete_purchase(
        self,
        selenium_login_page: SeleniumLoginPage,
        selenium_inventory_page: SeleniumInventoryPage,
        selenium_cart_page: SeleniumCartPage,
        selenium_checkout_page: SeleniumCheckoutPage
    ):
        item_1 = "Sauce Labs Backpack"
        item_2 = "Sauce Labs Bolt T-Shirt"

        with allure.step("1. Вход в систему SauceDemo"):
            selenium_login_page.open().login(username="standard_user", password="secret_sauce")

        with allure.step(f"2. Добавление товаров '{item_1}' и '{item_2}'"):
            selenium_inventory_page.add_product_to_cart(item_1)
            selenium_inventory_page.add_product_to_cart(item_2)
            assert selenium_inventory_page.get_cart_count() == 2

        with allure.step("3. Переход в корзину и проверка наличия добавленных товаров"):
            selenium_inventory_page.go_to_cart()
            items = selenium_cart_page.get_item_names()
            assert item_1 in items
            assert item_2 in items

        with allure.step("4. Оформление заказа (Шаг 1: ввод данных покупателя)"):
            selenium_cart_page.proceed_to_checkout()
            selenium_checkout_page.fill_step_one(
                first_name="Дмитрий",
                last_name="Смирнов",
                postal_code="190000"
            )

        with allure.step("5. Проверка корректности финансового расчета (Шаг 2)"):
            financials = selenium_checkout_page.get_summary_financials()
            subtotal = financials["subtotal"]
            tax = financials["tax"]
            total = financials["total"]

            assert subtotal > 0, "Сумма товаров должна быть больше 0"
            assert tax > 0, "Налог должен быть больше 0"
            assert round(subtotal + tax, 2) == round(total, 2), "Сумма Total должна быть равна Subtotal + Tax"

        with allure.step("6. Завершение заказа и проверка финального подтверждения"):
            header_text = selenium_checkout_page.finish_order()
            assert "Thank you for your order!" in header_text
