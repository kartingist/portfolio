import allure
import pytest
from typing import List
from backend.api_clients.jsonplaceholder_client import JsonPlaceholderClient
from backend.models.jsonplaceholder_models import (
    UserItem,
    CreateUserPayload,
    CreateUserResponse,
    PostItem
)
from backend.data.data_generator import fake

@allure.epic("Бэкенд API")
@allure.feature("Пользователи и социальный граф (JSONPlaceholder)")
class TestJsonPlaceholderUsersSuite:

    @allure.story("Список пользователей")
    @allure.title("Получение полного списка пользователей и строгая валидация контракта")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.api
    @pytest.mark.contract
    @pytest.mark.smoke
    def test_get_users_list_contract_validation(self, jsonplaceholder_client: JsonPlaceholderClient):
        with allure.step("Отправка запроса GET /users"):
            response = jsonplaceholder_client.get_users()

        with allure.step("Проверка статус-кода 200 OK"):
            assert response.status_code == 200

        with allure.step("Валидация каждого пользователя через Pydantic модель UserItem"):
            users_raw = response.json()
            assert len(users_raw) == 10
            users = [UserItem.model_validate(u) for u in users_raw]
            for user in users:
                assert user.id > 0
                assert len(user.name) > 0
                assert "@" in user.email

    @allure.story("Детализация пользователя")
    @allure.title("Получение данных одного пользователя по ID")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.api
    @pytest.mark.smoke
    def test_get_single_user_by_id(self, jsonplaceholder_client: JsonPlaceholderClient):
        user_id = 1
        with allure.step(f"Запрос пользователя #{user_id}"):
            response = jsonplaceholder_client.get_user(user_id=user_id)

        with allure.step("Проверка статус-кода 200 OK"):
            assert response.status_code == 200

        with allure.step("Проверка данных пользователя Leanne Graham"):
            user = UserItem.model_validate(response.json())
            assert user.id == user_id
            assert user.name == "Leanne Graham"
            assert user.email == "Sincere@april.biz"

    @allure.story("Детализация пользователя")
    @allure.title("Запрос несуществующего пользователя (404 Not Found)")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.api
    @pytest.mark.negative
    def test_get_user_not_found(self, jsonplaceholder_client: JsonPlaceholderClient):
        invalid_id = 9999
        with allure.step(f"Запрос пользователя с несуществующим ID #{invalid_id}"):
            response = jsonplaceholder_client.get_user(user_id=invalid_id)

        with allure.step("Проверка статус-кода 404 Not Found"):
            assert response.status_code == 404

    @allure.story("Управление пользователями")
    @allure.title("Создание нового пользователя (POST /users)")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.api
    @pytest.mark.crud
    def test_create_user(self, jsonplaceholder_client: JsonPlaceholderClient):
        payload = CreateUserPayload(
            name=fake.name(),
            username=fake.user_name(),
            email=fake.email(),
            phone=fake.phone_number(),
            website=fake.domain_name()
        )

        with allure.step("Отправка запроса POST /users"):
            response = jsonplaceholder_client.create_user(payload)

        with allure.step("Проверка статус-кода 201 Created"):
            assert response.status_code == 201

        with allure.step("Валидация полей созданного пользователя"):
            created_user = CreateUserResponse.model_validate(response.json())
            assert created_user.id == 11
            assert created_user.name == payload.name
            assert created_user.email == payload.email

    @allure.story("Управление пользователями")
    @allure.title("Удаление пользователя (DELETE /users/{id})")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.api
    @pytest.mark.crud
    def test_delete_user(self, jsonplaceholder_client: JsonPlaceholderClient):
        with allure.step("Удаление пользователя #1"):
            response = jsonplaceholder_client.delete_user(user_id=1)

        with allure.step("Проверка успешного статус-кода 200 OK"):
            assert response.status_code == 200

    @allure.story("Вложенные ресурсы")
    @allure.title("Получение связанных постов пользователя (GET /users/{id}/posts)")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.api
    def test_get_user_posts(self, jsonplaceholder_client: JsonPlaceholderClient):
        user_id = 2
        with allure.step(f"Запрос постов пользователя #{user_id}"):
            response = jsonplaceholder_client.get_user_posts(user_id=user_id)

        with allure.step("Проверка статус-кода 200 OK"):
            assert response.status_code == 200

        with allure.step("Валидация списка постов и принадлежности автору"):
            posts_raw = response.json()
            assert len(posts_raw) > 0
            posts = [PostItem.model_validate(p) for p in posts_raw]
            for post in posts:
                assert post.userId == user_id
                assert len(post.title) > 0
                assert len(post.body) > 0
