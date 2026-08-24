import pytest

def pytest_addoption(parser):
    """
    Добавление CLI-флагов для управления отображением браузера и скоростью прогона UI-тестов.
    """
    parser.addoption(
        "--headed",
        action="store_true",
        default=False,
        help="Запуск браузеров в видимом графическом режиме (с окном браузера)"
    )
    parser.addoption(
        "--slowmo",
        type=int,
        default=0,
        help="Задержка между действиями в миллисекундах для наглядного наблюдения (например, --slowmo 500)"
    )
