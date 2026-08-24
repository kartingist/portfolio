import pytest
import logging
from typing import Generator
from backend.api_clients.restful_booker_client import RestfulBookerClient
from backend.api_clients.dummyjson_client import DummyJsonClient
from backend.api_clients.jsonplaceholder_client import JsonPlaceholderClient
from backend.data.data_generator import TestDataFactory
from backend.models.booking_models import BookingResponse

logger = logging.getLogger(__name__)

@pytest.fixture(scope="session")
def booker_client() -> RestfulBookerClient:
    """Фикстура, предоставляющая инициализированный HTTP-клиент Restful Booker API."""
    return RestfulBookerClient()

@pytest.fixture(scope="session")
def dummyjson_client() -> DummyJsonClient:
    """Фикстура, предоставляющая инициализированный HTTP-клиент DummyJSON API."""
    return DummyJsonClient()

@pytest.fixture(scope="session")
def jsonplaceholder_client() -> JsonPlaceholderClient:
    """Фикстура, предоставляющая инициализированный HTTP-клиент JSONPlaceholder API."""
    return JsonPlaceholderClient()

@pytest.fixture(scope="session")
def auth_token(booker_client: RestfulBookerClient) -> str:
    """Фикстура, генерирующая активный токен аутентификации для Restful Booker."""
    response = booker_client.create_token(username="admin", password="password123")
    assert response.status_code == 200, f"Ошибка авторизации: получен статус {response.status_code}"
    token = response.json().get("token")
    assert token, "Токен авторизации не был возвращен в теле ответа"
    return token

@pytest.fixture
def booking_data():
    """Генерирует случайные валидные данные для создания бронирования."""
    return TestDataFactory.generate_booking_data()

@pytest.fixture
def created_booking(booker_client: RestfulBookerClient, auth_token: str) -> Generator[BookingResponse, None, None]:
    """
    Фикстура, которая динамически создает бронирование перед тестом (Setup),
    передает объект BookingResponse в тест, а после завершения теста
    гарантированно удаляет созданную сущность (Teardown).
    """
    data = TestDataFactory.generate_booking_data()
    response = booker_client.create_booking(data)
    assert response.status_code == 200, f"Не удалось создать тестовое бронирование: {response.text}"
    
    booking_res = BookingResponse.model_validate(response.json())
    logger.info(f"Создано тестовое бронирование #{booking_res.bookingid}")
    
    yield booking_res

    # Teardown: удаление созданной брони для сохранения чистоты окружения
    try:
        cleanup_resp = booker_client.delete_booking(booking_res.bookingid, token=auth_token)
        logger.info(f"Удалено тестовое бронирование #{booking_res.bookingid} со статусом {cleanup_resp.status_code}")
    except Exception as e:
        logger.warning(f"Не удалось удалить бронирование #{booking_res.bookingid}: {e}")
