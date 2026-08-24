import allure
from playwright.sync_api import Page, Locator
from frontend.playwright.pages.base_page import BasePage

class LoginPage(BasePage):
    """
    Page Object страницы авторизации SauceDemo (https://www.saucedemo.com)
    """
    URL = "https://www.saucedemo.com/"

    def __init__(self, page: Page):
        super().__init__(page)
        self.username_input: Locator = page.locator('[data-test="username"]')
        self.password_input: Locator = page.locator('[data-test="password"]')
        self.login_button: Locator = page.locator('[data-test="login-button"]')
        self.error_container: Locator = page.locator('[data-test="error"]')

    def open(self) -> "LoginPage":
        self.navigate(self.URL)
        return self

    @allure.step("Авторизация пользователя '{username}'")
    def login(self, username: str, password: str) -> None:
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def get_error_message(self) -> str:
        with allure.step("Получение текста сообщения об ошибке"):
            self.error_container.wait_for(state="visible")
            return self.error_container.inner_text()
