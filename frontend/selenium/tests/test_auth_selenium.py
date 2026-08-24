import allure
import pytest
from frontend.selenium.pages.saucedemo_pages import SeleniumLoginPage, SeleniumInventoryPage

@allure.epic("Фронтенд UI (Selenium 4)")
@allure.feature("Аутентификация и валидация форм (SauceDemo)")
class TestAuthSeleniumSuite:

    @allure.story("Успешная авторизация")
    @allure.title("Selenium: Успешный вход со стандартным пользователем (standard_user)")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.ui
    @pytest.mark.selenium
    @pytest.mark.smoke
    def test_selenium_successful_login(
        self,
        selenium_login_page: SeleniumLoginPage,
        selenium_inventory_page: SeleniumInventoryPage
    ):
        with allure.step("Открытие формы входа SauceDemo"):
            selenium_login_page.open()

        with allure.step("Ввод учетных данных standard_user"):
            selenium_login_page.login(username="standard_user", password="secret_sauce")

        with allure.step("Проверка успешного редиректа на страницу каталога"):
            assert "inventory.html" in selenium_login_page.get_current_url()

    @allure.story("Блокировка аккаунта")
    @allure.title("Selenium: Проверка ошибки для заблокированного пользователя (locked_out_user)")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.ui
    @pytest.mark.selenium
    @pytest.mark.negative
    def test_selenium_locked_out_user(self, selenium_login_page: SeleniumLoginPage):
        with allure.step("Открытие формы входа"):
            selenium_login_page.open()

        with allure.step("Попытка входа пользователем locked_out_user"):
            selenium_login_page.login(username="locked_out_user", password="secret_sauce")

        with allure.step("Проверка текста ошибки о блокировке"):
            error = selenium_login_page.get_error_message()
            assert "Epic sadface: Sorry, this user has been locked out." in error
