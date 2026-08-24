import allure
import re
from typing import List
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.remote.webdriver import WebDriver
from frontend.selenium.pages.base_page import BaseSeleniumPage

class SeleniumLoginPage(BaseSeleniumPage):
    URL = "https://www.saucedemo.com/"
    
    USERNAME_INPUT = (By.CSS_SELECTOR, '[data-test="username"]')
    PASSWORD_INPUT = (By.CSS_SELECTOR, '[data-test="password"]')
    LOGIN_BUTTON = (By.CSS_SELECTOR, '[data-test="login-button"]')
    ERROR_MESSAGE = (By.CSS_SELECTOR, '[data-test="error"]')

    def open(self) -> "SeleniumLoginPage":
        self.navigate(self.URL)
        return self

    @allure.step("Selenium: Авторизация пользователя '{username}'")
    def login(self, username: str, password: str) -> None:
        self.type(self.USERNAME_INPUT, username)
        self.type(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)

    def get_error_message(self) -> str:
        with allure.step("Selenium: Получение текста ошибки авторизации"):
            return self.get_text(self.ERROR_MESSAGE)

class SeleniumInventoryPage(BaseSeleniumPage):
    INVENTORY_ITEMS = (By.CSS_SELECTOR, '.inventory_item')
    SORT_SELECT = (By.CSS_SELECTOR, '[data-test="product-sort-container"]')
    SHOPPING_CART_LINK = (By.CSS_SELECTOR, '.shopping_cart_link')
    CART_BADGE = (By.CSS_SELECTOR, '.shopping_cart_badge')
    ITEM_PRICES = (By.CSS_SELECTOR, '.inventory_item_price')

    @allure.step("Selenium: Добавление товара '{product_name}' в корзину")
    def add_product_to_cart(self, product_name: str) -> None:
        xpath = f"//div[@class='inventory_item' and .//div[text()='{product_name}']]//button"
        self.click((By.XPATH, xpath))

    @allure.step("Selenium: Сортировка товаров по значению '{option_val}'")
    def sort_products(self, option_val: str) -> None:
        select_elem = self.find_visible(self.SORT_SELECT)
        select = Select(select_elem)
        select.select_by_value(option_val)

    def get_all_prices(self) -> List[float]:
        with allure.step("Selenium: Получение списка всех цен"):
            elems = self.find_all(self.ITEM_PRICES)
            return [float(e.text.replace("$", "").strip()) for e in elems]

    def get_cart_count(self) -> int:
        with allure.step("Selenium: Проверка количества товаров в корзине"):
            badges = self.driver.find_elements(*self.CART_BADGE)
            return int(badges[0].text) if badges else 0

    @allure.step("Selenium: Переход в корзину")
    def go_to_cart(self) -> None:
        self.click(self.SHOPPING_CART_LINK)

class SeleniumCartPage(BaseSeleniumPage):
    CHECKOUT_BUTTON = (By.CSS_SELECTOR, '[data-test="checkout"]')
    CART_ITEM_NAMES = (By.CSS_SELECTOR, '.inventory_item_name')

    def get_item_names(self) -> List[str]:
        with allure.step("Selenium: Получение названий товаров в корзине"):
            elems = self.find_all(self.CART_ITEM_NAMES)
            return [e.text for e in elems]

    @allure.step("Selenium: Переход к Checkout")
    def proceed_to_checkout(self) -> None:
        self.click(self.CHECKOUT_BUTTON)

class SeleniumCheckoutPage(BaseSeleniumPage):
    FIRST_NAME = (By.CSS_SELECTOR, '[data-test="firstName"]')
    LAST_NAME = (By.CSS_SELECTOR, '[data-test="lastName"]')
    POSTAL_CODE = (By.CSS_SELECTOR, '[data-test="postalCode"]')
    CONTINUE_BTN = (By.CSS_SELECTOR, '[data-test="continue"]')
    
    SUBTOTAL_LABEL = (By.CSS_SELECTOR, '.summary_subtotal_label')
    TAX_LABEL = (By.CSS_SELECTOR, '.summary_tax_label')
    TOTAL_LABEL = (By.CSS_SELECTOR, '.summary_total_label')
    FINISH_BTN = (By.CSS_SELECTOR, '[data-test="finish"]')
    COMPLETE_HEADER = (By.CSS_SELECTOR, '.complete-header')

    @allure.step("Selenium: Заполнение информации о покупателе: {first_name} {last_name}, {postal_code}")
    def fill_step_one(self, first_name: str, last_name: str, postal_code: str) -> None:
        self.type(self.FIRST_NAME, first_name)
        self.type(self.LAST_NAME, last_name)
        self.type(self.POSTAL_CODE, postal_code)
        self.click(self.CONTINUE_BTN)

    def get_summary_financials(self) -> dict:
        with allure.step("Selenium: Считывание финансовых сумм заказа (Subtotal, Tax, Total)"):
            sub_text = self.get_text(self.SUBTOTAL_LABEL)
            tax_text = self.get_text(self.TAX_LABEL)
            tot_text = self.get_text(self.TOTAL_LABEL)

            sub_val = float(re.search(r'\$([\d\.]+)', sub_text).group(1))
            tax_val = float(re.search(r'\$([\d\.]+)', tax_text).group(1))
            tot_val = float(re.search(r'\$([\d\.]+)', tot_text).group(1))

            return {"subtotal": sub_val, "tax": tax_val, "total": tot_val}

    @allure.step("Selenium: Завершение заказа (Finish)")
    def finish_order(self) -> str:
        self.click(self.FINISH_BTN)
        return self.get_text(self.COMPLETE_HEADER)
