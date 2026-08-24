import allure
import requests
from typing import Any, Dict, Optional
from backend.api_clients.base_client import BaseApiClient
from backend.models.jsonplaceholder_models import CreateUserPayload
from backend.models.jsonplaceholder_advanced_models import CreatePostPayload

class JsonPlaceholderClient(BaseApiClient):
    """
    Клиент для взаимодействия с открытым REST API сервисом JSONPlaceholder: https://jsonplaceholder.typicode.com
    """
    def __init__(self, base_url: str = "https://jsonplaceholder.typicode.com", timeout: int = 15):
        super().__init__(base_url=base_url, timeout=timeout)
        self.default_headers = {
            "Content-Type": "application/json; charset=UTF-8"
        }

    # --- Пользователи (Users) ---
    @allure.step("JSONPlaceholder: Получение списка пользователей")
    def get_users(self, params: Optional[Dict[str, Any]] = None) -> requests.Response:
        return self.get("users", params=params, headers=self.default_headers)

    @allure.step("JSONPlaceholder: Получение пользователя #{user_id}")
    def get_user(self, user_id: int) -> requests.Response:
        return self.get(f"users/{user_id}", headers=self.default_headers)

    @allure.step("JSONPlaceholder: Создание пользователя")
    def create_user(self, payload: CreateUserPayload) -> requests.Response:
        return self.post("users", json_data=payload.model_dump(), headers=self.default_headers)

    @allure.step("JSONPlaceholder: Полное обновление пользователя #{user_id}")
    def update_user(self, user_id: int, payload: Dict[str, Any]) -> requests.Response:
        return self.put(f"users/{user_id}", json_data=payload, headers=self.default_headers)

    @allure.step("JSONPlaceholder: Удаление пользователя #{user_id}")
    def delete_user(self, user_id: int) -> requests.Response:
        return self.delete(f"users/{user_id}", headers=self.default_headers)

    # --- Публикации и посты (Posts) ---
    @allure.step("JSONPlaceholder: Получение всех постов")
    def get_posts(self, params: Optional[Dict[str, Any]] = None) -> requests.Response:
        return self.get("posts", params=params, headers=self.default_headers)

    @allure.step("JSONPlaceholder: Получение поста #{post_id}")
    def get_post(self, post_id: int) -> requests.Response:
        return self.get(f"posts/{post_id}", headers=self.default_headers)

    @allure.step("JSONPlaceholder: Создание нового поста")
    def create_post(self, payload: CreatePostPayload) -> requests.Response:
        return self.post("posts", json_data=payload.model_dump(), headers=self.default_headers)

    @allure.step("JSONPlaceholder: Полное обновление поста #{post_id} (PUT)")
    def update_post(self, post_id: int, payload: Dict[str, Any]) -> requests.Response:
        return self.put(f"posts/{post_id}", json_data=payload, headers=self.default_headers)

    @allure.step("JSONPlaceholder: Частичное обновление поста #{post_id} (PATCH)")
    def patch_post(self, post_id: int, payload: Dict[str, Any]) -> requests.Response:
        return self.patch(f"posts/{post_id}", json_data=payload, headers=self.default_headers)

    @allure.step("JSONPlaceholder: Удаление поста #{post_id}")
    def delete_post(self, post_id: int) -> requests.Response:
        return self.delete(f"posts/{post_id}", headers=self.default_headers)

    @allure.step("JSONPlaceholder: Получение постов пользователя #{user_id}")
    def get_user_posts(self, user_id: int) -> requests.Response:
        return self.get("posts", params={"userId": user_id}, headers=self.default_headers)

    # --- Комментарии (Comments) ---
    @allure.step("JSONPlaceholder: Получение комментариев к посту #{post_id}")
    def get_post_comments(self, post_id: int) -> requests.Response:
        return self.get(f"posts/{post_id}/comments", headers=self.default_headers)

    # --- Задачи (Todos) ---
    @allure.step("JSONPlaceholder: Получение списка задач")
    def get_todos(self, params: Optional[Dict[str, Any]] = None) -> requests.Response:
        return self.get("todos", params=params, headers=self.default_headers)

    # --- Альбомы и фото (Albums & Photos) ---
    @allure.step("JSONPlaceholder: Получение фотографий альбома #{album_id}")
    def get_album_photos(self, album_id: int) -> requests.Response:
        return self.get(f"albums/{album_id}/photos", headers=self.default_headers)
