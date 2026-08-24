import allure
import pytest
from playwright.sync_api import Page
from frontend.playwright.pages.the_internet_pages import (
    DynamicLoadingPage,
    AlertsPage,
    HoversPage
)

@allure.epic("Фронтенд UI (Playwright)")
@allure.feature("Сложные UI взаимодействия (The Internet)")
class TestTheInternetPlaywrightSuite:

    @allure.story("Динамическая подгрузка элементов")
    @allure.title("Явное ожидание появления элемента после AJAX-запроса (Dynamic Loading #2)")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.ui
    @pytest.mark.playwright
    @pytest.mark.smoke
    def test_dynamic_loading_element(self, page: Page):
        dynamic_page = DynamicLoadingPage(page)

        with allure.step("Открытие страницы Dynamic Loading"):
            dynamic_page.open()

        with allure.step("Запуск подгрузки и ожидание завершения спиннера"):
            text = dynamic_page.trigger_dynamic_loading()

        with allure.step("Проверка появившегося скрытого текста"):
            assert text == "Hello World!"

    @allure.story("Диалоговые окна JavaScript")
    @allure.title("Перехват и взаимодействие с JS Prompt диалогом")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.ui
    @pytest.mark.playwright
    def test_javascript_prompt_dialog(self, page: Page):
        alerts_page = AlertsPage(page)
        test_message = "Playwright Automation Text"

        with allure.step("Открытие страницы JS Alerts"):
            alerts_page.open()

        with allure.step("Вызов Prompt, передача значения в диалог и подтверждение"):
            alerts_page.trigger_prompt_and_accept(prompt_text=test_message)

        with allure.step("Проверка отображения введенного текста в результате страницы"):
            result = alerts_page.get_result_message()
            assert f"You entered: {test_message}" in result

    @allure.story("Наведение мыши (Hovers)")
    @allure.title("Наведение курсора мыши на аватары пользователей для раскрытия скрытого профиля")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.ui
    @pytest.mark.playwright
    @pytest.mark.parametrize("user_index,expected_name", [
        (0, "name: user1"),
        (1, "name: user2"),
        (2, "name: user3")
    ])
    def test_mouse_hover_on_user_cards(self, page: Page, user_index: int, expected_name: str):
        hovers_page = HoversPage(page)

        with allure.step("Открытие страницы Hovers"):
            hovers_page.open()

        with allure.step(f"Наведение курсора на аватар #{user_index + 1}"):
            caption_text = hovers_page.hover_over_user(user_index=user_index)

        with allure.step(f"Проверка отображения подписи '{expected_name}'"):
            assert expected_name in caption_text
