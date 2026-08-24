import allure
import pytest
from frontend.playwright.pages.login_page import LoginPage
from frontend.playwright.pages.inventory_page import InventoryPage
from frontend.playwright.pages.cart_page import CartPage
from frontend.playwright.pages.checkout_page import (
    CheckoutStepOnePage,
    CheckoutStepTwoPage,
    CheckoutCompletePage
)

@allure.epic("Фронтенд UI (Playwright)")
@allure.feature("Сквозные E2E сценарии покупки (E-Commerce)")
class TestE2EPurchasePlaywrightSuite:

    @allure.story("Покупка товаров")
    @allure.title("Полный E2E цикл оформления заказа: Выбор 2 товаров -> Корзина -> Ввод данных -> Оплата -> Успех")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.ui
    @pytest.mark.playwright
    @pytest.mark.smoke
    def test_complete_e2e_purchase_flow(
        self,
        login_page: LoginPage,
        inventory_page: InventoryPage,
        cart_page: CartPage,
        checkout_step_one_page: CheckoutStepOnePage,
        checkout_step_two_page: CheckoutStepTwoPage,
        checkout_complete_page: CheckoutCompletePage
    ):
        item_1 = "Sauce Labs Backpack"
        item_2 = "Sauce Labs Bike Light"

        with allure.step("1. Авторизация под standard_user"):
            login_page.open().login(username="standard_user", password="secret_sauce")

        with allure.step("2. Добавление товаров в корзину"):
            inventory_page.add_product_to_cart(item_1)
            inventory_page.add_product_to_cart(item_2)
            assert inventory_page.get_cart_badge_count() == 2

        with allure.step("3. Переход в корзину и проверка позиций"):
            inventory_page.go_to_cart()
            cart_items = cart_page.get_cart_item_names()
            assert item_1 in cart_items
            assert item_2 in cart_items

        with allure.step("4. Переход к оформлению (Checkout: Step One)"):
            cart_page.proceed_to_checkout()
            checkout_step_one_page.fill_information(
                first_name="Алексей",
                last_name="Иванов",
                postal_code="101000"
            )

        with allure.step("5. Проверка финансового расчета (Checkout: Step Two)"):
            subtotal = checkout_step_two_page.get_subtotal()
            tax = checkout_step_two_page.get_tax()
            total = checkout_step_two_page.get_total()

            assert subtotal > 0, "Сумма товаров должна быть больше 0"
            assert tax > 0, "Налог должен быть больше 0"
            assert round(subtotal + tax, 2) == round(total, 2), "Итоговая сумма (Total) должна строго равняться Subtotal + Tax"

        with allure.step("6. Завершение заказа (Finish)"):
            checkout_step_two_page.finish_checkout()

        with allure.step("7. Проверка подтверждения оформленного заказа"):
            header = checkout_complete_page.get_completion_header()
            assert "Thank you for your order!" in header
