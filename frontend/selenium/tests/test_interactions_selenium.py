import allure
import pytest
from selenium.webdriver.remote.webdriver import WebDriver
from frontend.selenium.pages.the_internet_pages import (
    SeleniumDynamicLoadingPage,
    SeleniumAlertsPage
)

@allure.epic("Фронтенд UI (Selenium 4)")
@allure.feature("Сложные взаимодействия и явные ожидания (The Internet)")
class TestInteractionsSeleniumSuite:

    @allure.story("Явные ожидания (Explicit Waits)")
    @allure.title("Selenium: Ожидание динамически загружаемого элемента через WebDriverWait (Dynamic Loading #2)")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.ui
    @pytest.mark.selenium
    @pytest.mark.smoke
    def test_selenium_dynamic_loading(self, driver: WebDriver):
        dynamic_page = SeleniumDynamicLoadingPage(driver)

        with allure.step("Открытие страницы Dynamic Loading"):
            dynamic_page.open()

        with allure.step("Клик по кнопке Start и ожидание через WebDriverWait + EC.visibility_of_element_located"):
            result_text = dynamic_page.trigger_and_wait()

        with allure.step("Проверка появившегося скрытого текста"):
            assert result_text == "Hello World!"

    @allure.story("JavaScript Диалоги")
    @allure.title("Selenium: Взаимодействие с JS Prompt через driver.switch_to.alert")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.ui
    @pytest.mark.selenium
    def test_selenium_js_prompt(self, driver: WebDriver):
        alerts_page = SeleniumAlertsPage(driver)
        prompt_input = "Selenium WebDriver Test Message"

        with allure.step("Открытие страницы JS Alerts"):
            alerts_page.open()

        with allure.step("Вызов Prompt, переключение контекста на Alert и ввод текста"):
            alerts_page.prompt_and_accept(prompt_input)

        with allure.step("Проверка отображения введенного текста на веб-странице"):
            result = alerts_page.get_result()
            assert f"You entered: {prompt_input}" in result
