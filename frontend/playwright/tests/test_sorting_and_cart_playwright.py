import allure
import pytest
from frontend.playwright.pages.login_page import LoginPage
from frontend.playwright.pages.inventory_page import InventoryPage

@allure.epic("Фронтенд UI (Playwright)")
@allure.feature("Витрина товаров и корзина (SauceDemo)")
class TestSortingAndCartPlaywrightSuite:

    @allure.story("Сортировка каталога")
    @allure.title("Сортировка товаров по цене: от дешевых к дорогим (Price: low to high)")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.ui
    @pytest.mark.playwright
    def test_sort_products_price_low_to_high(self, login_page: LoginPage, inventory_page: InventoryPage):
        with allure.step("Вход в систему"):
            login_page.open().login(username="standard_user", password="secret_sauce")

        with allure.step("Выбор сортировки по возрастанию цены 'lohi'"):
            inventory_page.sort_products_by("lohi")

        with allure.step("Проверка, что список цен строго возрастает"):
            prices = inventory_page.get_all_product_prices()
            assert prices == sorted(prices), f"Цены не отсортированы по возрастанию: {prices}"

    @allure.story("Сортировка каталога")
    @allure.title("Сортировка товаров по алфавиту: от Z к A (Name: Z to A)")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.ui
    @pytest.mark.playwright
    def test_sort_products_name_z_to_a(self, login_page: LoginPage, inventory_page: InventoryPage):
        with allure.step("Вход в систему"):
            login_page.open().login(username="standard_user", password="secret_sauce")

        with allure.step("Выбор сортировки 'za'"):
            inventory_page.sort_products_by("za")

        with allure.step("Проверка обратного алфавитного порядка"):
            titles = inventory_page.get_all_product_titles()
            assert titles == sorted(titles, reverse=True), f"Названия не отсортированы Z -> A: {titles}"

    @allure.story("Счетчик корзины")
    @allure.title("Динамическое обновление счетчика корзины при добавлении и удалении товаров")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.ui
    @pytest.mark.playwright
    def test_cart_badge_counter_updates(self, login_page: LoginPage, inventory_page: InventoryPage):
        product_name = "Sauce Labs Onesie"

        with allure.step("Вход в систему"):
            login_page.open().login(username="standard_user", password="secret_sauce")

        with allure.step("Изначальный счетчик корзины равен 0"):
            assert inventory_page.get_cart_badge_count() == 0

        with allure.step(f"Добавление товара '{product_name}' в корзину"):
            inventory_page.add_product_to_cart(product_name)
            assert inventory_page.get_cart_badge_count() == 1

        with allure.step(f"Удаление товара '{product_name}' из витрины"):
            inventory_page.remove_product_from_inventory(product_name)
            assert inventory_page.get_cart_badge_count() == 0
