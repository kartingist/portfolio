# 🌐 Frontend UI Testing: Selenium WebDriver

Модуль классической автоматизации браузера на базе **Selenium 4 + WebDriver Manager**.

## 🏗 Архитектура
- **WebDriver Manager:** Автоматическое скачивание и синхронизация актуальных версий драйверов (ChromeDriver/GeckoDriver).
- **Explicit Waits (WebDriverWait + expected_conditions):** Отказ от `time.sleep` в пользу надежных динамических ожиданий.
- **Page Object Pattern:** Чистая инкапсуляция веб-элементов и сценариев взаимодействия.

## 🚀 Запуск тестов
```bash
pytest frontend/selenium/tests -v -m selenium
```
