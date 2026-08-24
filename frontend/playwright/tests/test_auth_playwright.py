import allure
import pytest
from frontend.playwright.pages.login_page import LoginPage
from frontend.playwright.pages.inventory_page import InventoryPage

@allure.epic("Фронтенд UI (Playwright)")
@allure.feature("Аутентификация и авторизация (SauceDemo)")
class TestAuthPlaywrightSuite:

    @allure.story("Успешный вход")
    @allure.title("Успешная авторизация со стандартными учетными данными (standard_user)")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.ui
    @pytest.mark.playwright
    @pytest.mark.smoke
    def test_successful_login(self, login_page: LoginPage, inventory_page: InventoryPage):
        with allure.step("Открытие главной страницы SauceDemo"):
            login_page.open()

        with allure.step("Ввод логина standard_user и пароля secret_sauce"):
            login_page.login(username="standard_user", password="secret_sauce")

        with allure.step("Проверка успешного перехода в каталог товаров"):
            assert "inventory.html" in login_page.get_current_url()
            assert inventory_page.inventory_items.count() > 0

    @allure.story("Блокировка аккаунта")
    @allure.title("Попытка входа заблокированным пользователем (locked_out_user)")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.ui
    @pytest.mark.playwright
    @pytest.mark.negative
    def test_locked_out_user_error(self, login_page: LoginPage):
        with allure.step("Открытие страницы авторизации"):
            login_page.open()

        with allure.step("Ввод заблокированного пользователя locked_out_user"):
            login_page.login(username="locked_out_user", password="secret_sauce")

        with allure.step("Проверка отображения сообщения о блокировке"):
            error = login_page.get_error_message()
            assert "Epic sadface: Sorry, this user has been locked out." in error

    @allure.story("Валидация пустых полей")
    @allure.title("Попытка отправки пустой формы авторизации")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.ui
    @pytest.mark.playwright
    @pytest.mark.negative
    def test_empty_credentials_error(self, login_page: LoginPage):
        with allure.step("Открытие формы входа"):
            login_page.open()

        with allure.step("Клик по кнопке Login без ввода данных"):
            login_page.login(username="", password="")

        with allure.step("Проверка валидационного сообщения 'Username is required'"):
            error = login_page.get_error_message()
            assert "Epic sadface: Username is required" in error
