import allure
import requests
from typing import Any, Dict, List, Optional
from backend.api_clients.base_client import BaseApiClient
from backend.models.booking_models import (
    BookingData,
    BookingResponse,
    AuthRequest,
    AuthResponse,
    BookingIdItem
)

class RestfulBookerClient(BaseApiClient):
    """
    Клиент для взаимодействия с API сервиса бронирования Restful-Booker: https://restful-booker.herokuapp.com
    """
    def __init__(self, base_url: str = "https://restful-booker.herokuapp.com", timeout: int = 15):
        super().__init__(base_url=base_url, timeout=timeout)
        self.default_headers = {
            "Content-Type": "application/json",
            "Accept": "application/json"
        }

    @allure.step("RestfulBooker: Создание токена авторизации")
    def create_token(self, username: str = "admin", password: str = "password123") -> requests.Response:
        payload = AuthRequest(username=username, password=password).model_dump()
        return self.post("auth", json_data=payload, headers=self.default_headers)

    @allure.step("RestfulBooker: Получение списка ID всех бронирований")
    def get_booking_ids(self, params: Optional[Dict[str, Any]] = None) -> requests.Response:
        return self.get("booking", params=params, headers=self.default_headers)

    @allure.step("RestfulBooker: Получение бронирования по ID #{booking_id}")
    def get_booking(self, booking_id: int) -> requests.Response:
        return self.get(f"booking/{booking_id}", headers=self.default_headers)

    @allure.step("RestfulBooker: Создание нового бронирования")
    def create_booking(self, booking_data: BookingData) -> requests.Response:
        return self.post("booking", json_data=booking_data.model_dump(), headers=self.default_headers)

    @allure.step("RestfulBooker: Полное обновление бронирования #{booking_id}")
    def update_booking(self, booking_id: int, booking_data: BookingData, token: str) -> requests.Response:
        headers = self.default_headers.copy()
        headers["Cookie"] = f"token={token}"
        return self.put(f"booking/{booking_id}", json_data=booking_data.model_dump(), headers=headers)

    @allure.step("RestfulBooker: Частичное обновление бронирования #{booking_id}")
    def partial_update_booking(self, booking_id: int, partial_data: Dict[str, Any], token: str) -> requests.Response:
        headers = self.default_headers.copy()
        headers["Cookie"] = f"token={token}"
        return self.patch(f"booking/{booking_id}", json_data=partial_data, headers=headers)

    @allure.step("RestfulBooker: Удаление бронирования #{booking_id}")
    def delete_booking(self, booking_id: int, token: str) -> requests.Response:
        headers = self.default_headers.copy()
        headers["Cookie"] = f"token={token}"
        return self.delete(f"booking/{booking_id}", headers=headers)
