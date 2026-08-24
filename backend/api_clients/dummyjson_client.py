import allure
import requests
from typing import Any, Dict, Optional, List
from backend.api_clients.base_client import BaseApiClient
from backend.models.dummyjson_models import AuthLoginRequest
from backend.models.dummyjson_ecommerce_models import AddCartPayload

class DummyJsonClient(BaseApiClient):
    """
    Клиент для взаимодействия с API интернет-магазина DummyJSON: https://dummyjson.com
    """
    def __init__(self, base_url: str = "https://dummyjson.com", timeout: int = 15):
        super().__init__(base_url=base_url, timeout=timeout)
        self.default_headers = {
            "Content-Type": "application/json",
            "Accept": "application/json"
        }

    @allure.step("DummyJSON: Авторизация пользователя ({username})")
    def login(self, username: str = "emilys", password: str = "emilyspass") -> requests.Response:
        payload = AuthLoginRequest(username=username, password=password).model_dump()
        return self.post("auth/login", json_data=payload, headers=self.default_headers)

    @allure.step("DummyJSON: Запрос защищенного профиля пользователя (auth/me)")
    def get_current_user_profile(self, token: str) -> requests.Response:
        headers = self.default_headers.copy()
        headers["Authorization"] = f"Bearer {token}"
        return self.get("auth/me", headers=headers)

    @allure.step("DummyJSON: Получение списка товаров (limit={limit}, skip={skip})")
    def get_products(self, limit: int = 10, skip: int = 0) -> requests.Response:
        params = {"limit": limit, "skip": skip}
        return self.get("products", params=params, headers=self.default_headers)

    @allure.step("DummyJSON: Получение товара по ID #{product_id}")
    def get_product(self, product_id: int) -> requests.Response:
        return self.get(f"products/{product_id}", headers=self.default_headers)

    @allure.step("DummyJSON: Поиск товаров по запросу '{query}'")
    def search_products(self, query: str) -> requests.Response:
        return self.get("products/search", params={"q": query}, headers=self.default_headers)

    @allure.step("DummyJSON: Получение товаров категории '{category}'")
    def get_products_by_category(self, category: str) -> requests.Response:
        return self.get(f"products/category/{category}", headers=self.default_headers)

    @allure.step("DummyJSON: Получение всех категорий товаров")
    def get_categories(self) -> requests.Response:
        return self.get("products/categories", headers=self.default_headers)

    @allure.step("DummyJSON: Получение всех корзин")
    def get_carts(self, limit: int = 10, skip: int = 0) -> requests.Response:
        params = {"limit": limit, "skip": skip}
        return self.get("carts", params=params, headers=self.default_headers)

    @allure.step("DummyJSON: Получение корзины по ID #{cart_id}")
    def get_cart(self, cart_id: int) -> requests.Response:
        return self.get(f"carts/{cart_id}", headers=self.default_headers)

    @allure.step("DummyJSON: Получение корзин пользователя #{user_id}")
    def get_user_carts(self, user_id: int) -> requests.Response:
        return self.get(f"carts/user/{user_id}", headers=self.default_headers)

    @allure.step("DummyJSON: Добавление новой корзины")
    def add_cart(self, payload: AddCartPayload) -> requests.Response:
        return self.post("carts/add", json_data=payload.model_dump(), headers=self.default_headers)

    @allure.step("DummyJSON: Удаление корзины #{cart_id}")
    def delete_cart(self, cart_id: int) -> requests.Response:
        return self.delete(f"carts/{cart_id}", headers=self.default_headers)
