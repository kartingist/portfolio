# 🚀 QA Automation & Performance Engineering Portfolio

<p align="center">
  <img src="https://img.shields.io/github/actions/workflow/status/kartingist/portfolio/tests.yml?branch=main&label=CI%2FCD%20Pipeline&logo=githubactions&logoColor=white" alt="CI/CD Status">
  <img src="https://img.shields.io/badge/Allure_Report-Live_Dashboard-FF7043?logo=allure&logoColor=white" alt="Allure Report">
  <img src="https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Playwright-1.47+-2EAD33?logo=playwright&logoColor=white" alt="Playwright">
  <img src="https://img.shields.io/badge/Selenium-4.25+-43B02A?logo=selenium&logoColor=white" alt="Selenium">
  <img src="https://img.shields.io/badge/Locust-2.31+-8BC34A?logo=locust&logoColor=white" alt="Locust">
  <img src="https://img.shields.io/badge/k6-0.56+-7D64FF?logo=k6&logoColor=white" alt="k6">
</p>

Комплексный репозиторий автоматизации тестирования и оценки производительности, демонстрирующий современные инженерные практики в области QA Automation (Backend REST API, Frontend Playwright/Selenium UI, Load & Performance Testing, CI/CD).

> 📊 **Живой интерактивный Allure-отчет доступен на GitHub Pages:**  
> 👉 [https://kartingist.github.io/portfolio/](https://kartingist.github.io/portfolio/)

---

## 🛠 Технологический стек

| Направление | Стек технологий и библиотек |
| :--- | :--- |
| **Ядро & Тест-раннер** | Python 3.11+, Pytest, Pytest-xdist (Parallelization), Pytest-sugar |
| **Отчетность** | Allure Report v2.32, Allure-pytest, cURL-аттачи, авто-скриншоты при падениях |
| **Backend API** | Requests, Pydantic v2 (Strict Contracts/DTO), Faker, Curlify |
| **Frontend UI (Modern)** | Playwright Python, Page Object Model (POM), Dialog Handlers, Dynamic Waits |
| **Frontend UI (Classic)** | Selenium WebDriver 4, WebDriver Manager, WebDriverWait & Expected Conditions |
| **Load & Performance** | Locust (Python, Web UI & Headless), Grafana k6 (JavaScript, Stages & Thresholds) |
| **CI/CD & DevOps** | GitHub Actions, GitHub Pages, Linux, Docker ready |

---

## 📁 Архитектура репозитория

```text
qa_portfolio/
├── .github/
│   └── workflows/
│       └── tests.yml              # 🔄 CI/CD Pipeline (автозапуск + публикация Allure на GH Pages)
│
├── backend/                       # ⚡ REST API Automation (55 Automated Tests)
│   ├── api_clients/               # Клиентский слой (BaseApiClient, Restful-Booker, JSONPlaceholder, DummyJSON)
│   ├── models/                    # Pydantic v2 схемы (строгие DTO и контрактная валидация)
│   ├── data/                      # Фабрики генерации тестовых данных (Faker)
│   ├── tests/                     # Тестовые сьюты (CRUD, Auth, Filters, Pagination, Errors)
│   │   ├── test_auth.py
│   │   ├── test_booking_crud.py
│   │   ├── test_booking_filters.py
│   │   ├── test_booking_edge_cases.py
│   │   ├── test_dummyjson_products.py
│   │   ├── test_dummyjson_ecommerce.py
│   │   ├── test_jsonplaceholder_users.py
│   │   ├── test_jsonplaceholder_advanced.py
│   │   └── test_intentional_failures_demo.py # 16 дефектов бэкенда для Allure
│   └── conftest.py                # Сессионные клиенты, токены и авто-клинап (Teardown)
│
├── frontend/                      # 🎭 Frontend UI Automation (20 Automated Tests)
│   ├── playwright/                # Модуль Playwright (POM, авто-скриншоты при падении)
│   │   ├── pages/                 # Page Objects (LoginPage, InventoryPage, CartPage, CheckoutPages, TheInternet)
│   │   ├── tests/                 # Тестовые сьюты Playwright
│   │   │   ├── test_auth_playwright.py
│   │   │   ├── test_e2e_purchase_playwright.py
│   │   │   ├── test_sorting_and_cart_playwright.py
│   │   │   ├── test_the_internet_playwright.py
│   │   │   └── test_intentional_ui_failures_demo.py # 3 дефекта UI со скриншотами
│   │   └── conftest.py
│   │
│   └── selenium/                  # Модуль Selenium WebDriver 4 (POM, WebDriverWait)
│       ├── pages/                 # Page Objects для Selenium
│       ├── tests/                 # Тестовые сьюты Selenium
│       │   ├── test_auth_selenium.py
│       │   ├── test_e2e_purchase_selenium.py
│       │   └── test_interactions_selenium.py
│       └── conftest.py
│
├── load/                          # 🚀 Load & Performance Testing
│   ├── k6/                        # Grafana k6 сценарии (JavaScript)
│   │   └── scripts/
│   │       ├── smoke_test.js      # Минимальный Smoke тест базовой доступности
│   │       ├── load_test_stages.js# Ступенчатый тест с разгоном, удержанием и SLA проверками
│   │       ├── stress_test.js     # Стресс-тест пиковой нагрузки до точки деградации
│   │       └── spike_test.js      # Спайк-тест резких всплесков трафика (Flash Sale)
│   │
│   └── locust/                    # Python Locust сценарии
│       ├── locustfile.py          # Многопользовательские персоны (Browsing, Active Shopper)
│       ├── locust.conf            # Конфигурация по умолчанию
│       └── locust_report.html     # Сгенерированный HTML-отчет производительности
│
├── categories.json                # Конфигурация категорий дефектов Allure
├── requirements.txt               # Зависимости проекта
├── pytest.ini                     # Конфигурация Pytest с Allure, маркерами и логированием
└── README.md                      # Документация проекта
```

---

## ⚡ Инструкции по запуску тестов

### 1. Подготовка виртуального окружения
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
```

### 2. Запуск функциональных тестов (Backend + Frontend)

```bash
# Запуск полного сьюта (75 тестов) в 4 параллельных потока:
pytest -n 4

# Запуск ТОЛЬКО стабильных тестов без намеренных дефектов:
pytest -m "not intentional_failure" -n 4

# Визуальный UI запуск в окне браузера с замедлением 500ms:
pytest frontend/playwright/tests/test_e2e_purchase_playwright.py --headed --slowmo 500
```

### 3. Запуск нагрузочного тестирования (Load & Performance)

#### 🦗 Locust (Python)
```bash
# Интерактивный запуск с Web UI дашбордом (http://localhost:8089):
locust -f load/locust/locustfile.py --web-port 8089

# Автоматический Headless запуск с выгрузкой HTML отчета:
locust --config load/locust/locust.conf --headless -u 20 -r 5 --run-time 30s
```

#### ⚡ Grafana k6 (JavaScript)
```bash
# 1. Smoke тест (быстрая проверка SLA):
k6 run load/k6/scripts/smoke_test.js

# 2. Ступенчатый нагрузочный тест (Ramp-up -> Sustained -> Ramp-down):
k6 run load/k6/scripts/load_test_stages.js

# 3. Стресс-тест до 40 VU:
k6 run load/k6/scripts/stress_test.js

# 4. Спайк-тест резких всплесков трафика:
k6 run load/k6/scripts/spike_test.js
```

### 4. Генерация и просмотр Allure отчетов локально
```bash
allure serve allure-results
```
