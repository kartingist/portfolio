# 🦗 Load Testing: Locust

Python-сценарии распределенного нагрузочного тестирования на базе **Locust**.

## 🎯 Назначение
- Проверка RPS, latency и ошибок при многопользовательских сценариях взаимодействия с REST API.
- Поддержка Web UI дашборда и Headless CI/CD режима.

## 🚀 Запуск сценариев
```bash
# Запуск с Web UI (http://localhost:8089)
locust -f load/locust/locustfile.py

# Запуск в headless режиме (например, 50 пользователей, 5 пользователей в сек, 1 мин)
locust -f load/locust/locustfile.py --headless -u 50 -r 5 --run-time 1m --host https://test.k6.io
```
