import allure
import pytest
from playwright.sync_api import Page, expect
from frontend.playwright.pages.login_page import LoginPage
from frontend.playwright.pages.inventory_page import InventoryPage

@allure.epic("Фронтенд UI (Playwright)")
@allure.feature("Демонстрация UI дефектов и скриншотов (Allure Showcase)")
class TestIntentionalUIFailuresDemoSuite:
    """
    Набор демонстрационных UI падений на Playwright:
    показывает прикрепление автоматических полноразмерных скриншотов,
    стектрейсов и DOM-состояния при падении локаторов и проверок.
    """

    @allure.story("Визуальные дефекты и текст")
    @allure.title("[ДЕФЕКТ UI] Неверный заголовок витрины: Ожидался текст 'Магазин Скидок'")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.ui
    @pytest.mark.playwright
    @pytest.mark.intentional_failure
    def test_fail_ui_header_text_mismatch(self, login_page: LoginPage, page: Page):
        with allure.step("1. Авторизация в системе SauceDemo"):
            login_page.open().login(username="standard_user", password="secret_sauce")

        with allure.step("2. Проверка основного заголовка каталога"):
            header_locator = page.locator('.title')
            actual_text = header_locator.inner_text()
            assert actual_text == "Магазин Скидок", (
                f"Текстовый дефект UI: Ожидался заголовок 'Магазин Скидок', но отображается '{actual_text}'"
            )

    @allure.story("Дефекты локаторов и таймауты")
    @allure.title("[ДЕФЕКТ UI] Отсутствие промо-баннера на странице товаров (Таймаут локатора)")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.ui
    @pytest.mark.playwright
    @pytest.mark.intentional_failure
    def test_fail_ui_missing_promotional_banner(self, login_page: LoginPage, page: Page):
        with allure.step("1. Вход в магазин под standard_user"):
            login_page.open().login(username="standard_user", password="secret_sauce")

        with allure.step("2. Поиск несуществующего промо-баннера с коротким таймаутом 2с"):
            promo_banner = page.locator('#holiday-black-friday-banner')
            is_visible = promo_banner.is_visible()
            assert is_visible, (
                "Дефект интерфейса: Рекламный баннер '#holiday-black-friday-banner' не найден на странице каталога"
            )

    @allure.story("Логика отображения цен")
    @allure.title("[ДЕФЕКТ UI] Некорректное отображение спеццены: Ожидалась скидка $1.99")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.ui
    @pytest.mark.playwright
    @pytest.mark.intentional_failure
    def test_fail_ui_product_price_display(self, login_page: LoginPage, inventory_page: InventoryPage):
        with allure.step("1. Вход в систему"):
            login_page.open().login(username="standard_user", password="secret_sauce")

        with allure.step("2. Проверка цены первого товара"):
            prices = inventory_page.get_all_product_prices()
            first_price = prices[0] if prices else 0.0
            assert first_price == 1.99, (
                f"Финансовый дефект UI: Цена первого товара отображается как ${first_price}, ожидалась акционная цена $1.99"
            )
