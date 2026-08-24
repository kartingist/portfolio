import allure
import pytest
from typing import Generator
from playwright.sync_api import sync_playwright, Playwright, Browser, Page
from frontend.playwright.pages.login_page import LoginPage
from frontend.playwright.pages.inventory_page import InventoryPage
from frontend.playwright.pages.cart_page import CartPage
from frontend.playwright.pages.checkout_page import (
    CheckoutStepOnePage,
    CheckoutStepTwoPage,
    CheckoutCompletePage
)

@pytest.fixture(scope="session")
def playwright_instance() -> Generator[Playwright, None, None]:
    """Инициализация экземпляра Playwright на время тестовой сессии."""
    with sync_playwright() as p:
        yield p

@pytest.fixture(scope="session")
def browser(playwright_instance: Playwright, request: pytest.FixtureRequest) -> Generator[Browser, None, None]:
    """Запуск инстанса браузера Chromium с поддержкой флагов --headed и --slowmo."""
    is_headed = request.config.getoption("--headed")
    slowmo_ms = request.config.getoption("--slowmo")
    
    # Если запущен с флагом --headed без явного slowmo, добавляем задержку 300мс для комфортного просмотра
    effective_slowmo = slowmo_ms if slowmo_ms > 0 else (300 if is_headed else 0)

    browser = playwright_instance.chromium.launch(
        headless=not is_headed,
        slow_mo=effective_slowmo,
        args=["--no-sandbox", "--disable-dev-shm-usage"]
    )
    yield browser
    browser.close()

@pytest.fixture(scope="function")
def page(browser: Browser, request: pytest.FixtureRequest) -> Generator[Page, None, None]:
    """Создание изолированного контекста страницы для каждого теста с авто-скриншотом при падении."""
    context = browser.new_context(
        viewport={"width": 1280, "height": 720},
        ignore_https_errors=True
    )
    page = context.new_page()
    yield page

    # При падении теста автоматически прикрепляем скриншот экрана к Allure-отчету
    failed = request.node.rep_call.failed if hasattr(request.node, "rep_call") else False
    if failed:
        screenshot = page.screenshot(full_page=True)
        allure.attach(
            screenshot,
            name=f"Скриншот_падения_{request.node.name}",
            attachment_type=allure.attachment_type.PNG
        )
    context.close()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Хук Pytest для перехвата статуса выполнения теста."""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)

@pytest.fixture
def login_page(page: Page) -> LoginPage:
    """Фикстура страницы авторизации LoginPage."""
    return LoginPage(page)

@pytest.fixture
def inventory_page(page: Page) -> InventoryPage:
    """Фикстура каталога товаров InventoryPage."""
    return InventoryPage(page)

@pytest.fixture
def cart_page(page: Page) -> CartPage:
    """Фикстура корзины товаров CartPage."""
    return CartPage(page)

@pytest.fixture
def checkout_step_one_page(page: Page) -> CheckoutStepOnePage:
    """Фикстура первого шага оформления заказа."""
    return CheckoutStepOnePage(page)

@pytest.fixture
def checkout_step_two_page(page: Page) -> CheckoutStepTwoPage:
    """Фикстура второго шага оформления заказа."""
    return CheckoutStepTwoPage(page)

@pytest.fixture
def checkout_complete_page(page: Page) -> CheckoutCompletePage:
    """Фикстура страницы завершения заказа."""
    return CheckoutCompletePage(page)
