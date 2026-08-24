import allure
from playwright.sync_api import Page, Locator, expect

class BasePage:
    """
    Базовый класс Page Object для Playwright с общими методами взаимодействия
    и автоматическим прикреплением скриншотов в Allure.
    """
    def __init__(self, page: Page):
        self.page = page

    def navigate(self, url: str) -> None:
        with allure.step(f"Переход по адресу: {url}"):
            self.page.goto(url, wait_until="domcontentloaded")

    def get_current_url(self) -> str:
        return self.page.url

    def get_title(self) -> str:
        return self.page.title()

    def take_screenshot(self, name: str = "Скриншот страницы") -> None:
        screenshot_bytes = self.page.screenshot(full_page=True)
        allure.attach(
            screenshot_bytes,
            name=name,
            attachment_type=allure.attachment_type.PNG
        )
