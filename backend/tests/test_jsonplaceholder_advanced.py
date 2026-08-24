import allure
import pytest
from typing import List
from backend.api_clients.jsonplaceholder_client import JsonPlaceholderClient
from backend.models.jsonplaceholder_advanced_models import (
    CommentItem,
    TodoItem,
    PhotoItem,
    CreatePostPayload,
    PostResponse
)
from backend.data.data_generator import fake

@allure.epic("Бэкенд API")
@allure.feature("Посты, комментарии и медиа (JSONPlaceholder)")
class TestJsonPlaceholderAdvancedSuite:

    @allure.story("Управление постами")
    @allure.title("Создание нового поста и валидация контракта (POST /posts)")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.api
    @pytest.mark.crud
    @pytest.mark.smoke
    def test_create_post(self, jsonplaceholder_client: JsonPlaceholderClient):
        payload = CreatePostPayload(
            title=fake.sentence(nb_words=6),
            body=fake.paragraph(nb_sentences=3),
            userId=1
        )

        with allure.step("Отправка запроса на создание поста"):
            response = jsonplaceholder_client.create_post(payload)

        with allure.step("Проверка статус-кода 201 Created"):
            assert response.status_code == 201

        with allure.step("Валидация созданного поста через Pydantic"):
            post = PostResponse.model_validate(response.json())
            assert post.id == 101
            assert post.title == payload.title
            assert post.body == payload.body
            assert post.userId == 1

    @allure.story("Управление постами")
    @allure.title("Полное обновление поста (PUT /posts/{id})")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.api
    @pytest.mark.crud
    def test_update_post_put(self, jsonplaceholder_client: JsonPlaceholderClient):
        post_id = 1
        updated_data = {
            "id": post_id,
            "title": "Обновленный заголовок поста",
            "body": "Обновленный текст содержимого поста.",
            "userId": 1
        }

        with allure.step(f"Обновление поста #{post_id} через PUT"):
            response = jsonplaceholder_client.update_post(post_id, updated_data)

        with allure.step("Проверка статус-кода 200 OK"):
            assert response.status_code == 200

        with allure.step("Проверка обновленных данных"):
            res = response.json()
            assert res["title"] == "Обновленный заголовок поста"
            assert res["body"] == "Обновленный текст содержимого поста."

    @allure.story("Управление постами")
    @allure.title("Частичное обновление поста (PATCH /posts/{id})")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.api
    @pytest.mark.crud
    def test_patch_post_title(self, jsonplaceholder_client: JsonPlaceholderClient):
        post_id = 1
        patch_payload = {"title": "Уникальный патченный заголовок"}

        with allure.step(f"Частичное обновление заголовка поста #{post_id}"):
            response = jsonplaceholder_client.patch_post(post_id, patch_payload)

        with allure.step("Проверка статус-кода 200 OK"):
            assert response.status_code == 200
            assert response.json()["title"] == "Уникальный патченный заголовок"

    @allure.story("Комментарии к публикациям")
    @allure.title("Получение комментариев к посту и проверка email комментаторов")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.api
    @pytest.mark.contract
    def test_get_post_comments(self, jsonplaceholder_client: JsonPlaceholderClient):
        post_id = 1
        with allure.step(f"Запрос комментариев для поста #{post_id}"):
            response = jsonplaceholder_client.get_post_comments(post_id=post_id)

        with allure.step("Проверка статус-кода 200 OK"):
            assert response.status_code == 200

        with allure.step("Валидация списка комментариев через Pydantic"):
            comments = [CommentItem.model_validate(c) for c in response.json()]
            assert len(comments) == 5
            for comment in comments:
                assert comment.postId == post_id
                assert "@" in comment.email
                assert len(comment.body) > 0

    @allure.story("Задачи (Todos)")
    @allure.title("Фильтрация задач по статусу завершенности (completed=true/false)")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.api
    @pytest.mark.parametrize("status", [True, False])
    def test_filter_todos_by_completion_status(self, jsonplaceholder_client: JsonPlaceholderClient, status: bool):
        with allure.step(f"Запрос задач со статусом completed={status}"):
            response = jsonplaceholder_client.get_todos(params={"completed": str(status).lower()})

        with allure.step("Проверка статус-кода 200 OK"):
            assert response.status_code == 200

        with allure.step("Проверка соответствия статуса каждого элемента"):
            todos = [TodoItem.model_validate(t) for t in response.json()]
            assert len(todos) > 0
            for todo in todos:
                assert todo.completed is status

    @allure.story("Медиа и альбомы")
    @allure.title("Получение фото из альбома и валидация URL изображений")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.api
    def test_get_album_photos(self, jsonplaceholder_client: JsonPlaceholderClient):
        album_id = 1
        with allure.step(f"Запрос фотографий альбома #{album_id}"):
            response = jsonplaceholder_client.get_album_photos(album_id=album_id)

        with allure.step("Проверка статус-кода 200 OK"):
            assert response.status_code == 200

        with allure.step("Валидация структуры фото и URL"):
            photos = [PhotoItem.model_validate(p) for p in response.json()]
            assert len(photos) == 50
            for photo in photos:
                assert photo.albumId == album_id
                assert photo.url.startswith("https://") or photo.url.startswith("http://")
