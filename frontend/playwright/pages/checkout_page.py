import allure
import re
from playwright.sync_api import Page, Locator
from frontend.playwright.pages.base_page import BasePage

class CheckoutStepOnePage(BasePage):
    """
    Page Object первого шага оформления заказа (ввод данных получателя)
    """
    def __init__(self, page: Page):
        super().__init__(page)
        self.first_name_input: Locator = page.locator('[data-test="firstName"]')
        self.last_name_input: Locator = page.locator('[data-test="lastName"]')
        self.postal_code_input: Locator = page.locator('[data-test="postalCode"]')
        self.continue_button: Locator = page.locator('[data-test="continue"]')
        self.error_container: Locator = page.locator('[data-test="error"]')

    @allure.step("Заполнение формы покупателя: {first_name} {last_name}, индекс: {postal_code}")
    def fill_information(self, first_name: str, last_name: str, postal_code: str) -> None:
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.postal_code_input.fill(postal_code)
        self.continue_button.click()

class CheckoutStepTwoPage(BasePage):
    """
    Page Object второго шага оформления заказа (проверка стоимости, налогов и подтверждение)
    """
    def __init__(self, page: Page):
        super().__init__(page)
        self.subtotal_label: Locator = page.locator('.summary_subtotal_label')
        self.tax_label: Locator = page.locator('.summary_tax_label')
        self.total_label: Locator = page.locator('.summary_total_label')
        self.finish_button: Locator = page.locator('[data-test="finish"]')

    def get_subtotal(self) -> float:
        with allure.step("Получение промежуточной суммы (Item total)"):
            text = self.subtotal_label.inner_text()
            match = re.search(r'\$([\d\.]+)', text)
            return float(match.group(1)) if match else 0.0

    def get_tax(self) -> float:
        with allure.step("Получение налога (Tax)"):
            text = self.tax_label.inner_text()
            match = re.search(r'\$([\d\.]+)', text)
            return float(match.group(1)) if match else 0.0

    def get_total(self) -> float:
        with allure.step("Получение итоговой суммы заказа (Total)"):
            text = self.total_label.inner_text()
            match = re.search(r'\$([\d\.]+)', text)
            return float(match.group(1)) if match else 0.0

    @allure.step("Нажатие кнопки подтверждения заказа (Finish)")
    def finish_checkout(self) -> None:
        self.finish_button.click()

class CheckoutCompletePage(BasePage):
    """
    Page Object страницы успешного завершения заказа
    """
    def __init__(self, page: Page):
        super().__init__(page)
        self.complete_header: Locator = page.locator('.complete-header')
        self.back_home_button: Locator = page.locator('[data-test="back-to-products"]')

    def get_completion_header(self) -> str:
        with allure.step("Получение текста подтверждения заказа"):
            return self.complete_header.inner_text()
