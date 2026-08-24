import allure
import pytest
from backend.api_clients.dummyjson_client import DummyJsonClient
from backend.models.dummyjson_models import ProductListResponse, ProductItem

@allure.epic("Бэкенд API")
@allure.feature("Каталог товаров и категории (DummyJSON)")
class TestDummyJsonProductsSuite:

    @allure.story("Список товаров")
    @allure.title("Получение списка товаров с пагинацией (limit & skip)")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.api
    @pytest.mark.contract
    @pytest.mark.smoke
    def test_get_products_pagination(self, dummyjson_client: DummyJsonClient):
        limit = 5
        skip = 10
        with allure.step(f"Запрос товаров: limit={limit}, skip={skip}"):
            response = dummyjson_client.get_products(limit=limit, skip=skip)

        with allure.step("Проверка статус-кода 200 OK"):
            assert response.status_code == 200

        with allure.step("Валидация схемы ProductListResponse и параметров пагинации"):
            data = ProductListResponse.model_validate(response.json())
            assert len(data.products) == limit
            assert data.limit == limit
            assert data.skip == skip
            assert data.total > 0

    @allure.story("Детализация товара")
    @allure.title("Получение детальной информации о продукте по ID")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.api
    @pytest.mark.smoke
    def test_get_single_product(self, dummyjson_client: DummyJsonClient):
        product_id = 1
        with allure.step(f"Запрос товара #{product_id}"):
            response = dummyjson_client.get_product(product_id)

        with allure.step("Проверка статус-кода 200 OK"):
            assert response.status_code == 200

        with allure.step("Валидация обязательных полей товара"):
            product = ProductItem.model_validate(response.json())
            assert product.id == product_id
            assert len(product.title) > 0
            assert product.price > 0

    @allure.story("Фильтрация по категориям")
    @allure.title("Фильтрация товаров по категории 'smartphones'")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.api
    def test_get_products_by_category(self, dummyjson_client: DummyJsonClient):
        category = "smartphones"
        with allure.step(f"Запрос товаров категории '{category}'"):
            response = dummyjson_client.get_products_by_category(category=category)

        with allure.step("Проверка статус-кода 200 OK"):
            assert response.status_code == 200

        with allure.step("Проверка принадлежности всех товаров выбранной категории"):
            results = ProductListResponse.model_validate(response.json())
            assert len(results.products) > 0
            for item in results.products:
                assert item.category == category

    @allure.story("Категории товаров")
    @allure.title("Получение списка всех категорий товаров")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.api
    def test_get_categories_list(self, dummyjson_client: DummyJsonClient):
        with allure.step("Запрос списка категорий"):
            response = dummyjson_client.get_categories()

        with allure.step("Проверка статус-кода 200 OK и структуры ответа"):
            assert response.status_code == 200
            categories = response.json()
            assert isinstance(categories, list)
            assert len(categories) > 0
