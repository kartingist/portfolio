import allure
from typing import List
from playwright.sync_api import Page, Locator
from frontend.playwright.pages.base_page import BasePage

class InventoryPage(BasePage):
    """
    Page Object витрины товаров SauceDemo
    """
    def __init__(self, page: Page):
        super().__init__(page)
        self.inventory_items: Locator = page.locator('.inventory_item')
        self.sort_select: Locator = page.locator('[data-test="product-sort-container"]')
        self.shopping_cart_link: Locator = page.locator('.shopping_cart_link')
        self.cart_badge: Locator = page.locator('.shopping_cart_badge')
        self.item_titles: Locator = page.locator('.inventory_item_name')
        self.item_prices: Locator = page.locator('.inventory_item_price')

    @allure.step("Сортировка товаров по значению: '{sort_option}'")
    def sort_products_by(self, sort_option: str) -> None:
        # sort_option: 'az', 'za', 'lohi', 'hilo'
        self.sort_select.select_option(sort_option)

    def get_all_product_titles(self) -> List[str]:
        with allure.step("Получение названий всех товаров на странице"):
            return self.item_titles.all_inner_texts()

    def get_all_product_prices(self) -> List[float]:
        with allure.step("Получение цен всех товаров на странице"):
            raw_prices = self.item_prices.all_inner_texts()
            return [float(p.replace("$", "").strip()) for p in raw_prices]

    @allure.step("Добавление товара '{product_name}' в корзину")
    def add_product_to_cart(self, product_name: str) -> None:
        item = self.page.locator('.inventory_item', has_text=product_name)
        add_btn = item.locator('button', has_text="Add to cart")
        add_btn.click()

    @allure.step("Удаление товара '{product_name}' из витрины")
    def remove_product_from_inventory(self, product_name: str) -> None:
        item = self.page.locator('.inventory_item', has_text=product_name)
        remove_btn = item.locator('button', has_text="Remove")
        remove_btn.click()

    def get_cart_badge_count(self) -> int:
        with allure.step("Проверка счетчика товаров на иконке корзины"):
            if self.cart_badge.is_visible():
                return int(self.cart_badge.inner_text())
            return 0

    @allure.step("Переход в корзину покупок")
    def go_to_cart(self) -> None:
        self.shopping_cart_link.click()
