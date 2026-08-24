import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webdriver import WebDriver
from frontend.selenium.pages.base_page import BaseSeleniumPage

class SeleniumDynamicLoadingPage(BaseSeleniumPage):
    URL = "https://the-internet.herokuapp.com/dynamic_loading/2"
    START_BTN = (By.CSS_SELECTOR, "#start button")
    FINISH_TEXT = (By.CSS_SELECTOR, "#finish h4")

    def open(self) -> "SeleniumDynamicLoadingPage":
        self.navigate(self.URL)
        return self

    @allure.step("Selenium: Запуск динамической загрузки и ожидание текста")
    def trigger_and_wait(self) -> str:
        self.click(self.START_BTN)
        elem = self.wait.until(EC.visibility_of_element_located(self.FINISH_TEXT))
        return elem.text

class SeleniumAlertsPage(BaseSeleniumPage):
    URL = "https://the-internet.herokuapp.com/javascript_alerts"
    JS_PROMPT_BTN = (By.CSS_SELECTOR, 'button[onclick="jsPrompt()"]')
    RESULT_TEXT = (By.ID, "result")

    def open(self) -> "SeleniumAlertsPage":
        self.navigate(self.URL)
        return self

    @allure.step("Selenium: Открытие JS Prompt, ввод '{text}' и подтверждение alert.accept()")
    def prompt_and_accept(self, text: str) -> None:
        self.click(self.JS_PROMPT_BTN)
        alert = self.wait.until(EC.alert_is_present())
        alert.send_keys(text)
        alert.accept()

    def get_result(self) -> str:
        with allure.step("Selenium: Чтение результата выполнения Prompt"):
            return self.get_text(self.RESULT_TEXT)
