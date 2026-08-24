import allure
import pytest
from backend.api_clients.restful_booker_client import RestfulBookerClient
from backend.api_clients.dummyjson_client import DummyJsonClient
from backend.models.booking_models import AuthResponse
from backend.models.dummyjson_models import AuthLoginResponse

@allure.epic("Бэкенд API")
@allure.feature("Аутентификация и безопасность")
class TestAuthSuite:

    @allure.story("Авторизация Restful Booker")
    @allure.title("Успешная аутентификация и генерация токена (Restful Booker)")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.api
    @pytest.mark.auth
    @pytest.mark.smoke
    def test_restful_booker_successful_auth(self, booker_client: RestfulBookerClient):
        with allure.step("Отправка запроса с валидными учетными данными"):
            response = booker_client.create_token(username="admin", password="password123")

        with allure.step("Проверка статус-кода 200 OK"):
            assert response.status_code == 200

        with allure.step("Валидация схемы ответа и наличия токена"):
            auth_data = AuthResponse.model_validate(response.json())
            assert auth_data.token is not None, "Токен не должен быть пустым"
            assert len(auth_data.token) > 0, "Длина токена должна быть > 0"

    @allure.story("Авторизация Restful Booker")
    @allure.title("Неуспешная аутентификация с неверным паролем")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.api
    @pytest.mark.auth
    @pytest.mark.negative
    def test_restful_booker_invalid_credentials(self, booker_client: RestfulBookerClient):
        with allure.step("Отправка запроса с неверным паролем"):
            response = booker_client.create_token(username="admin", password="wrongpassword")

        with allure.step("Проверка ответа сервера"):
            assert response.status_code == 200
            auth_data = AuthResponse.model_validate(response.json())
            assert auth_data.token is None
            assert auth_data.reason == "Bad credentials"

    @allure.story("Авторизация DummyJSON")
    @allure.title("Успешная JWT авторизация пользователя (DummyJSON)")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.api
    @pytest.mark.auth
    @pytest.mark.smoke
    def test_dummyjson_jwt_login(self, dummyjson_client: DummyJsonClient):
        with allure.step("Логин пользователя emilys"):
            response = dummyjson_client.login(username="emilys", password="emilyspass")

        with allure.step("Проверка успешного статус-кода 200"):
            assert response.status_code == 200

        with allure.step("Валидация JWT токенов и структуры пользователя"):
            user_auth = AuthLoginResponse.model_validate(response.json())
            assert user_auth.username == "emilys"
            assert user_auth.email is not None
            assert (user_auth.accessToken or user_auth.token) is not None
