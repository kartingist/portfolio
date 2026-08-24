import allure
from typing import Optional, Callable
from playwright.sync_api import Page, Locator, Dialog
from frontend.playwright.pages.base_page import BasePage

class DynamicLoadingPage(BasePage):
    """
    Page Object страницы Dynamic Loading (The Internet)
    """
    URL = "https://the-internet.herokuapp.com/dynamic_loading/2"

    def __init__(self, page: Page):
        super().__init__(page)
        self.start_button: Locator = page.locator('#start button')
        self.finish_text: Locator = page.locator('#finish h4')
        self.loading_bar: Locator = page.locator('#loading')

    def open(self) -> "DynamicLoadingPage":
        self.navigate(self.URL)
        return self

    @allure.step("Нажатие кнопки Start и ожидание динамической подгрузки элемента")
    def trigger_dynamic_loading(self) -> str:
        self.start_button.click()
        self.finish_text.wait_for(state="visible", timeout=10000)
        return self.finish_text.inner_text()

class AlertsPage(BasePage):
    """
    Page Object страницы JavaScript Alerts (The Internet)
    """
    URL = "https://the-internet.herokuapp.com/javascript_alerts"

    def __init__(self, page: Page):
        super().__init__(page)
        self.js_alert_button: Locator = page.locator('button[onclick="jsAlert()"]')
        self.js_confirm_button: Locator = page.locator('button[onclick="jsConfirm()"]')
        self.js_prompt_button: Locator = page.locator('button[onclick="jsPrompt()"]')
        self.result_text: Locator = page.locator('#result')

    def open(self) -> "AlertsPage":
        self.navigate(self.URL)
        return self

    @allure.step("Клик на JS Prompt и ввод текста '{prompt_text}'")
    def trigger_prompt_and_accept(self, prompt_text: str) -> None:
        def handle_dialog(dialog: Dialog):
            with allure.step(f"Обработка диалогового окна: ввод '{prompt_text}' и нажатие OK"):
                dialog.accept(prompt_text)

        self.page.once("dialog", handle_dialog)
        self.js_prompt_button.click()

    def get_result_message(self) -> str:
        with allure.step("Получение текста результата после закрытия диалога"):
            return self.result_text.inner_text()

class HoversPage(BasePage):
    """
    Page Object страницы Hovers (The Internet)
    """
    URL = "https://the-internet.herokuapp.com/hovers"

    def __init__(self, page: Page):
        super().__init__(page)
        self.figures: Locator = page.locator('.figure')

    def open(self) -> "HoversPage":
        self.navigate(self.URL)
        return self

    @allure.step("Наведение курсора мыши (hover) на аватар пользователя #{user_index}")
    def hover_over_user(self, user_index: int) -> str:
        figure = self.figures.nth(user_index)
        figure.locator('img').hover()
        caption = figure.locator('.figcaption h5')
        caption.wait_for(state="visible")
        return caption.inner_text()
