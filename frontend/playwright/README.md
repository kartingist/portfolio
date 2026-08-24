# 🎭 Frontend UI Testing: Playwright

Модуль автоматизации пользовательского интерфейса на базе **Playwright Python**.

## 🏗 Архитектура
- **Page Object Model (POM):** Изоляция локаторов и пользовательских действий в отдельные классы страниц.
- **Fixtures:** Управление жизненным циклом браузера, контекстами, преднастройкой авторизации (`storage_state`).
- **Network Interception:** Мокирование и перехват сетевых запросов (`page.route()`).
- **Allure Integration:** Автоматическое прикрепление скриншотов при падениях и видео прогонов.

## 🚀 Запуск тестов
```bash
# Установка браузеров
playwright install --with-deps

# Запуск UI сьюта в headless режиме
pytest frontend/playwright/tests -v -m playwright

# Запуск в UI режиме
pytest frontend/playwright/tests --headed
```
