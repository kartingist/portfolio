import allure
import pytest
from typing import Generator
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from frontend.selenium.pages.saucedemo_pages import (
    SeleniumLoginPage,
    SeleniumInventoryPage,
    SeleniumCartPage,
    SeleniumCheckoutPage
)

@pytest.fixture(scope="function")
def driver(request: pytest.FixtureRequest) -> Generator[webdriver.Chrome, None, None]:
    """
    Инициализация WebDriver Chrome с поддержкой headless и headed режимов
    и автоматическим скриншотом при падении теста в Allure.
    """
    is_headed = request.config.getoption("--headed")

    options = Options()
    if not is_headed:
        options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1280,720")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(2)
    
    yield driver

    # При падении теста автоматически прикрепляем скриншот к Allure
    failed = request.node.rep_call.failed if hasattr(request.node, "rep_call") else False
    if failed:
        png = driver.get_screenshot_as_png()
        allure.attach(
            png,
            name=f"Selenium_Скриншот_падения_{request.node.name}",
            attachment_type=allure.attachment_type.PNG
        )
    driver.quit()

@pytest.fixture
def selenium_login_page(driver: webdriver.Chrome) -> SeleniumLoginPage:
    """Фикстура страницы авторизации Selenium."""
    return SeleniumLoginPage(driver)

@pytest.fixture
def selenium_inventory_page(driver: webdriver.Chrome) -> SeleniumInventoryPage:
    """Фикстура каталога товаров Selenium."""
    return SeleniumInventoryPage(driver)

@pytest.fixture
def selenium_cart_page(driver: webdriver.Chrome) -> SeleniumCartPage:
    """Фикстура корзины товаров Selenium."""
    return SeleniumCartPage(driver)

@pytest.fixture
def selenium_checkout_page(driver: webdriver.Chrome) -> SeleniumCheckoutPage:
    """Фикстура оформления заказа Selenium."""
    return SeleniumCheckoutPage(driver)
