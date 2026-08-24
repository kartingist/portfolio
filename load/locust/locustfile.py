import random
import logging
from locust import HttpUser, task, between, tag, events

logger = logging.getLogger(__name__)

class BaseEcommerceUser(HttpUser):
    abstract = True
    host = "https://dummyjson.com"

class EcommerceBrowsingUser(BaseEcommerceUser):
    """
    Пользовательский сценарий: Просмотр каталога товаров и поиск (Read-Heavy).
    Имитирует поведение обычного покупателя с паузами между действиями от 1 до 3 секунд.
    """
    wait_time = between(1.0, 3.0)
    weight = 3

    @tag("browse", "smoke")
    @task(4)
    def view_products_catalog(self):
        """Запрос списка товаров с пагинацией"""
        skip = random.choice([0, 10, 20])
        with self.client.get(
            f"/products?limit=10&skip={skip}",
            name="GET /products?limit=10",
            catch_response=True
        ) as response:
            if response.status_code == 200:
                data = response.json()
                if len(data.get("products", [])) > 0:
                    response.success()
                else:
                    response.failure("Пустой список товаров в каталоге")
            else:
                response.failure(f"Ошибка получения каталога: {response.status_code}")

    @tag("browse", "search")
    @task(3)
    def search_products(self):
        """Поиск товаров по ключевым запросам"""
        query = random.choice(["phone", "laptop", "watch", "shoes", "bag"])
        with self.client.get(
            f"/products/search?q={query}",
            name="GET /products/search?q=[query]",
            catch_response=True
        ) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Поиск завершился со статусом {response.status_code}")

    @tag("browse")
    @task(2)
    def view_single_product_details(self):
        """Просмотр детальной карточки случайного товара"""
        product_id = random.randint(1, 30)
        with self.client.get(
            f"/products/{product_id}",
            name="GET /products/[id]",
            catch_response=True
        ) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Товар #{product_id} не найден: {response.status_code}")

    @tag("browse")
    @task(1)
    def view_categories_list(self):
        """Запрос доступных категорий товаров"""
        self.client.get("/products/categories", name="GET /products/categories")


class ActiveShopperUser(BaseEcommerceUser):
    """
    Пользовательский сценарий: Активный покупатель (Корзина, оформление заказов, создание постов).
    """
    wait_time = between(1.5, 4.0)
    weight = 2

    @tag("cart", "checkout")
    @task(3)
    def view_user_cart(self):
        """Просмотр корзины конкретного пользователя"""
        user_id = random.randint(1, 10)
        with self.client.get(
            f"/carts/user/{user_id}",
            name="GET /carts/user/[id]",
            catch_response=True
        ) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Ошибка получения корзины #{user_id}")

    @tag("write", "cart")
    @task(2)
    def add_item_to_cart(self):
        """Добавление случайных позиций в корзину (POST)"""
        payload = {
            "userId": random.randint(1, 10),
            "products": [
                {"id": random.randint(1, 20), "quantity": random.randint(1, 3)},
                {"id": random.randint(21, 40), "quantity": 1}
            ]
        }
        with self.client.post(
            "/carts/add",
            json=payload,
            name="POST /carts/add",
            catch_response=True
        ) as response:
            if response.status_code in [200, 201]:
                response.success()
            else:
                response.failure(f"Не удалось добавить товар в корзину: {response.status_code}")

    @tag("social", "write")
    @task(1)
    def create_user_post(self):
        """Публикация отзыва / поста пользователя"""
        payload = {
            "title": "Отличный сервис и быстрая доставка",
            "body": "Покупаю уже не первый раз, качество на высоте.",
            "userId": random.randint(1, 5)
        }
        with self.client.post(
            "/posts/add",
            json=payload,
            name="POST /posts/add",
            catch_response=True
        ) as response:
            if response.status_code in [200, 201]:
                response.success()
            else:
                response.failure(f"Ошибка создания поста: {response.status_code}")


@events.test_start.add_listener
def on_test_start(environment, **kwargs):
    logger.info("🚀 Нагрузочное тестирование Locust ЗАПУЩЕНО")

@events.test_stop.add_listener
def on_test_stop(environment, **kwargs):
    logger.info("🏁 Нагрузочное тестирование Locust ЗАВЕРШЕНО")
