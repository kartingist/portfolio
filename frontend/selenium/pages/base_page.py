import allure
from typing import List
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

class BaseSeleniumPage:
    """
    Базовый класс Page Object для Selenium 4 с надежными явными ожиданиями (Explicit Waits)
    и авто-аттачами скриншотов в Allure.
    """
    def __init__(self, driver: WebDriver, timeout: int = 10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def navigate(self, url: str) -> None:
        with allure.step(f"Selenium: Переход по адресу {url}"):
            self.driver.get(url)

    def find(self, locator: tuple) -> WebElement:
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_visible(self, locator: tuple) -> WebElement:
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator: tuple) -> List[WebElement]:
        self.wait.until(EC.presence_of_element_located(locator))
        return self.driver.find_elements(*locator)

    def click(self, locator: tuple) -> None:
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def type(self, locator: tuple, text: str) -> None:
        element = self.find_visible(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator: tuple) -> str:
        element = self.find_visible(locator)
        return element.text

    def get_current_url(self) -> str:
        return self.driver.current_url

    def take_screenshot(self, name: str = "Скриншот Selenium") -> None:
        png_bytes = self.driver.get_screenshot_as_png()
        allure.attach(
            png_bytes,
            name=name,
            attachment_type=allure.attachment_type.PNG
        )
