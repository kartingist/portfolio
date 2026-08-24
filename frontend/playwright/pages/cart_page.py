import allure
from typing import List
from playwright.sync_api import Page, Locator
from frontend.playwright.pages.base_page import BasePage

class CartPage(BasePage):
    """
    Page Object страницы корзины SauceDemo
    """
    def __init__(self, page: Page):
        super().__init__(page)
        self.cart_items: Locator = page.locator('.cart_item')
        self.item_names: Locator = page.locator('.inventory_item_name')
        self.checkout_button: Locator = page.locator('[data-test="checkout"]')
        self.continue_shopping_button: Locator = page.locator('[data-test="continue-shopping"]')

    def get_cart_item_names(self) -> List[str]:
        with allure.step("Получение названий товаров в корзине"):
            return self.item_names.all_inner_texts()

    @allure.step("Удаление товара '{product_name}' из корзины")
    def remove_item(self, product_name: str) -> None:
        item = self.page.locator('.cart_item', has_text=product_name)
        item.locator('button', has_text="Remove").click()

    @allure.step("Нажатие кнопки перехода к оформлению заказа (Checkout)")
    def proceed_to_checkout(self) -> None:
        self.checkout_button.click()
