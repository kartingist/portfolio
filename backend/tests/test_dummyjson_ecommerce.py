import allure
import pytest
from backend.api_clients.dummyjson_client import DummyJsonClient
from backend.models.dummyjson_ecommerce_models import (
    CartListResponse,
    CartItem,
    AddCartPayload,
    AddCartProductPayload,
    UserProfileMeResponse
)

@allure.epic("Бэкенд API")
@allure.feature("Интернет-магазин: Корзины и JWT безопасность (DummyJSON)")
class TestDummyJsonEcommerceSuite:

    @allure.story("Управление корзинами")
    @allure.title("Получение списка всех корзин с пагинацией")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.api
    @pytest.mark.smoke
    def test_get_carts_pagination(self, dummyjson_client: DummyJsonClient):
        limit = 5
        with allure.step(f"Запрос корзин: limit={limit}"):
            response = dummyjson_client.get_carts(limit=limit, skip=0)

        with allure.step("Проверка статус-кода 200 OK"):
            assert response.status_code == 200

        with allure.step("Валидация схемы корзин через Pydantic"):
            carts_data = CartListResponse.model_validate(response.json())
            assert len(carts_data.carts) == limit
            assert carts_data.total > 0
            for cart in carts_data.carts:
                assert cart.total >= 0
                assert len(cart.products) > 0

    @allure.story("Управление корзинами")
    @allure.title("Получение корзины по ID #{cart_id}")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.api
    def test_get_single_cart(self, dummyjson_client: DummyJsonClient):
        cart_id = 1
        with allure.step(f"Запрос корзины #{cart_id}"):
            response = dummyjson_client.get_cart(cart_id=cart_id)

        with allure.step("Проверка статус-кода 200 OK"):
            assert response.status_code == 200

        with allure.step("Валидация полей корзины"):
            cart = CartItem.model_validate(response.json())
            assert cart.id == cart_id
            assert cart.userId > 0
            assert cart.totalQuantity > 0

    @allure.story("Управление корзинами")
    @allure.title("Получение корзин конкретного пользователя")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.api
    def test_get_carts_for_user(self, dummyjson_client: DummyJsonClient):
        user_id = 5
        with allure.step(f"Запрос корзин для пользователя #{user_id}"):
            response = dummyjson_client.get_user_carts(user_id=user_id)

        with allure.step("Проверка статус-кода 200 OK"):
            assert response.status_code == 200

        with allure.step("Проверка принадлежности корзин пользователю"):
            user_carts = CartListResponse.model_validate(response.json())
            for cart in user_carts.carts:
                assert cart.userId == user_id

    @allure.story("Управление корзинами")
    @allure.title("Добавление новой корзины товаров (POST /carts/add)")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.api
    @pytest.mark.crud
    def test_add_new_cart(self, dummyjson_client: DummyJsonClient):
        payload = AddCartPayload(
            userId=1,
            products=[
                AddCartProductPayload(id=1, quantity=2),
                AddCartProductPayload(id=50, quantity=1)
            ]
        )

        with allure.step("Отправка запроса на добавление корзины"):
            response = dummyjson_client.add_cart(payload)

        with allure.step("Проверка успешного статус-кода 200/201"):
            assert response.status_code in [200, 201]

        with allure.step("Валидация расчетов стоимости в добавленной корзине"):
            created_cart = CartItem.model_validate(response.json())
            assert created_cart.userId == 1
            assert len(created_cart.products) >= 2
            assert created_cart.total > 0

    @allure.story("Безопасность и JWT профиль")
    @allure.title("Получение данных текущего пользователя по Bearer JWT токену (GET /auth/me)")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.api
    @pytest.mark.auth
    @pytest.mark.smoke
    def test_get_user_profile_via_bearer_token(self, dummyjson_client: DummyJsonClient):
        with allure.step("Авторизация пользователя и получение access токена"):
            login_resp = dummyjson_client.login(username="emilys", password="emilyspass")
            assert login_resp.status_code == 200
            token = login_resp.json().get("accessToken") or login_resp.json().get("token")

        with allure.step("Запрос профиля GET /auth/me с Bearer токеном"):
            me_resp = dummyjson_client.get_current_user_profile(token=token)

        with allure.step("Проверка статус-кода 200 OK"):
            assert me_resp.status_code == 200

        with allure.step("Валидация соответствия профиля авторизованного пользователя"):
            profile = UserProfileMeResponse.model_validate(me_resp.json())
            assert profile.username == "emilys"
            assert profile.email is not None
