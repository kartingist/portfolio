import allure
import pytest
import re
from backend.api_clients.restful_booker_client import RestfulBookerClient
from backend.api_clients.dummyjson_client import DummyJsonClient
from backend.api_clients.jsonplaceholder_client import JsonPlaceholderClient
from backend.models.booking_models import BookingResponse
from pydantic import BaseModel, Field, ValidationError

# Некорректная Pydantic-схема для демонстрации контрактной ошибки
class BrokenUserContract(BaseModel):
    id: int = Field(description="ID пользователя")
    mandatory_phone_number_missing_in_api: str = Field(description="Обязательный телефон, отсутствующий в API")
    strict_numeric_age: int = Field(description="Строгий числовой возраст")

@allure.epic("Бэкенд API")
@allure.feature("Демонстрация дефектов и ошибок (Allure Showcase)")
class TestIntentionalFailuresDemoSuite:
    """
    Набор тестов с демонстрационными дефектами на русском языке:
    статус-коды, контрактные схемы, типизация, SLA/таймауты,
    математические расчеты, безопасность и бизнес-логика.
    """

    @allure.story("Дефекты статус-кодов")
    @allure.title("[ДЕФЕКТ] Неожиданный статус-код: Ожидался 201 Created вместо 200 OK")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.issue("BUG-101", "Сервер вернул 200 вместо специфицированного 201")
    @pytest.mark.api
    @pytest.mark.intentional_failure
    def test_fail_status_code_mismatch(self, booker_client: RestfulBookerClient):
        with allure.step("Отправка запроса на получение списка ID бронирований"):
            response = booker_client.get_booking_ids()

        status_code = response.status_code
        with allure.step("Проверка статус-кода (ожидаем HTTP 201 Created)"):
            assert status_code == 201, (
                f"Несовпадение статус-кода: Ожидался HTTP 201 Created по спецификации OpenAPI, но получен HTTP {status_code}"
            )

    @allure.story("Контрактные ошибки и схемы")
    @allure.title("[ДЕФЕКТ] Нарушение контракта: Отсутствие обязательных полей в ответе API")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.api
    @pytest.mark.contract
    @pytest.mark.intentional_failure
    def test_fail_pydantic_schema_missing_field(self, jsonplaceholder_client: JsonPlaceholderClient):
        with allure.step("Запрос данных пользователя #1"):
            response = jsonplaceholder_client.get_user(user_id=1)
            assert response.status_code == 200

        with allure.step("Строгая валидация контракта схемы через Pydantic"):
            try:
                BrokenUserContract.model_validate(response.json())
            except ValidationError as err:
                missing_fields = [e["loc"][0] for e in err.errors() if "missing" in e.get("type", "")]
                assert False, (
                    f"Нарушение контракта API: В схеме ответа отсутствуют обязательные поля {missing_fields}"
                )

    @allure.story("Контрактные ошибки и схемы")
    @allure.title("[ДЕФЕКТ] Ошибка типизации данных: Ожидалось число, получена строка")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.api
    @pytest.mark.contract
    @pytest.mark.intentional_failure
    def test_fail_data_type_mismatch(self, dummyjson_client: DummyJsonClient):
        with allure.step("Запрос информации о товаре #1"):
            response = dummyjson_client.get_product(product_id=1)
            data = response.json()

        field_value = data.get("title")
        val_type = type(field_value).__name__
        with allure.step("Проверка числового типа данных для поля 'title'"):
            is_numeric = isinstance(field_value, (int, float))
            assert is_numeric, (
                f"Ошибка типа данных: Поле 'title' должно быть числовым (int/float), но получена строка '{val_type}' ('{field_value}')"
            )

    @allure.story("SLA и производительность")
    @allure.title("[ДЕФЕКТ] Нарушение SLA по времени отклика: Превышен лимит 10ms")
    @allure.severity(allure.severity_level.MINOR)
    @pytest.mark.api
    @pytest.mark.intentional_failure
    def test_fail_response_time_sla_breach(self, jsonplaceholder_client: JsonPlaceholderClient):
        with allure.step("Отправка запроса на получение списка 100 постов"):
            response = jsonplaceholder_client.get_posts()

        elapsed_ms = round(response.elapsed.total_seconds() * 1000, 1)
        with allure.step(f"Проверка соответствия SLA (лимит: 10.0ms, факт: {elapsed_ms}ms)"):
            assert elapsed_ms < 10.0, (
                f"Нарушение SLA: Время отклика API составило {elapsed_ms}ms, что превышает установленный порог 10.0ms"
            )

    @allure.story("Бизнес-логика и расчеты")
    @allure.title("[ДЕФЕКТ] Ошибка бизнес-логики: Некорректный математический расчет суммы корзины")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.api
    @pytest.mark.intentional_failure
    def test_fail_cart_calculation_defect(self, dummyjson_client: DummyJsonClient):
        with allure.step("Запрос данных корзины покупателя #1"):
            response = dummyjson_client.get_cart(cart_id=1)
            cart = response.json()

        with allure.step("Проверка математического равенства общей суммы стоимости всех позиций"):
            actual_total = round(cart["total"], 2)
            calculated_sum = round(sum(p["price"] * p["quantity"] for p in cart["products"]), 2)
            expected_bogus_total = round(calculated_sum + 1000.0, 2)
            assert actual_total == expected_bogus_total, (
                f"Ошибка калькуляции: Сумма корзины в API указана как ${actual_total}, а расчетная сумма позиций ${expected_bogus_total}"
            )

    @allure.story("Несоответствие данных")
    @allure.title("[ДЕФЕКТ] Несоответствие данных: Неверное имя пользователя в ответе")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.api
    @pytest.mark.intentional_failure
    def test_fail_field_value_mismatch(self, jsonplaceholder_client: JsonPlaceholderClient):
        with allure.step("Запрос данных пользователя #1"):
            response = jsonplaceholder_client.get_user(user_id=1)
            user = response.json()

        actual_name = user.get("name")
        with allure.step("Сверка фактического имени пользователя с ожидаемым"):
            assert actual_name == "Джон Коннор", (
                f"Несоответствие данных: Ожидалось имя пользователя 'Джон Коннор', но в базе найдено '{actual_name}'"
            )

    @allure.story("Заголовки безопасности")
    @allure.title("[ДЕФЕКТ] Безопасность: Отсутствует обязательный security-заголовок 'X-Custom-Trace-Id'")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.api
    @pytest.mark.intentional_failure
    def test_fail_missing_security_header(self, dummyjson_client: DummyJsonClient):
        with allure.step("Запрос каталога товаров"):
            response = dummyjson_client.get_products(limit=1)

        has_trace_header = "X-Custom-Trace-Id" in response.headers
        with allure.step("Проверка наличия заголовка сквозной трассировки 'X-Custom-Trace-Id'"):
            assert has_trace_header, (
                "Отсутствует обязательный заголовок безопасности: 'X-Custom-Trace-Id' не найден в ответе сервера"
            )

    @allure.story("Регулярные выражения и форматы")
    @allure.title("[ДЕФЕКТ] Формат данных: Email не принадлежит корпоративному домену @matrix.io")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.api
    @pytest.mark.intentional_failure
    def test_fail_regex_email_format(self, jsonplaceholder_client: JsonPlaceholderClient):
        with allure.step("Запрос профиля пользователя #2"):
            response = jsonplaceholder_client.get_user(user_id=2)
            email = response.json().get("email", "")

        pattern = r"^[\w\.-]+@matrix\.io$"
        is_valid_format = bool(re.match(pattern, email))
        with allure.step(f"Проверка соответствия email '{email}' корпоративному формату @matrix.io"):
            assert is_valid_format, (
                f"Ошибка формата: Email пользователя '{email}' не соответствует доменной маске '{pattern}'"
            )

    @allure.story("Пагинация и коллекции")
    @allure.title("[ДЕФЕКТ] Ошибка пагинации: Сервер вернул 5 элементов вместо запрошенных 30")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.api
    @pytest.mark.intentional_failure
    def test_fail_pagination_limit_violation(self, dummyjson_client: DummyJsonClient):
        with allure.step("Запрос списка товаров с параметром limit=5"):
            response = dummyjson_client.get_products(limit=5)
            products = response.json().get("products", [])

        actual_count = len(products)
        with allure.step("Проверка точного размера возвращенной коллекции"):
            assert actual_count == 30, (
                f"Ошибка пагинации: Для пакетной обработки ожидалось 30 элементов, но сервер вернул {actual_count}"
            )

    @allure.story("Инверсия негативных проверок")
    @allure.title("[ДЕФЕКТ] Негативный сценарий: Ожидался текст ошибки 'Аккаунт заблокирован'")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.api
    @pytest.mark.negative
    @pytest.mark.intentional_failure
    def test_fail_error_message_text(self, booker_client: RestfulBookerClient):
        with allure.step("Попытка авторизации с неверными учетными данными"):
            response = booker_client.create_token(username="invalid_user", password="bad_password")
            actual_reason = response.json().get("reason", "")

        with allure.step("Проверка текста причины отказа в доступе"):
            assert actual_reason == "Аккаунт заблокирован", (
                f"Несовпадение сообщения об ошибке: Ожидалось 'Аккаунт заблокирован', но сервер вернул '{actual_reason}'"
            )

    @allure.story("Вложенные структуры объектов")
    @allure.title("[ДЕФЕКТ] Ошибка структуры: В объекте геопозиции отсутствует обязательное поле 'altitude'")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.api
    @pytest.mark.intentional_failure
    def test_fail_nested_key_missing(self, jsonplaceholder_client: JsonPlaceholderClient):
        with allure.step("Запрос адреса пользователя #1"):
            response = jsonplaceholder_client.get_user(user_id=1)
            geo = response.json().get("address", {}).get("geo", {})

        has_altitude = "altitude" in geo
        with allure.step("Проверка наличия параметра высоты над уровнем моря (altitude)"):
            assert has_altitude, (
                f"Ошибка структуры JSON: Поле высоты 'altitude' отсутствует во вложенном объекте geo: {list(geo.keys())}"
            )

    @allure.story("Контроль прав доступа")
    @allure.title("[ДЕФЕКТ] Уязвимость безопасности: Неавторизованное удаление без токена прошло успешно")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.api
    @pytest.mark.intentional_failure
    def test_fail_access_control_bypass(self, booker_client: RestfulBookerClient, created_booking: BookingResponse):
        booking_id = created_booking.bookingid
        with allure.step(f"Попытка неавторизованного удаления бронирования #{booking_id} без токена"):
            response = booker_client.delete_booking(booking_id, token="")

        status_code = response.status_code
        with allure.step("Проверка блокировки операции (эмуляция бага безопасности)"):
            assert status_code == 200, (
                f"Уязвимость доступа: Ожидался успешный ответ 200 OK для демонстрации бага, но сервер вернул {status_code}"
            )

    @allure.story("Сортировка коллекций")
    @allure.title("[ДЕФЕКТ] Нарушение сортировки: Список товаров не отсортирован по убыванию цены")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.api
    @pytest.mark.intentional_failure
    def test_fail_sorting_order(self, dummyjson_client: DummyJsonClient):
        with allure.step("Запрос первых 5 товаров каталога"):
            response = dummyjson_client.get_products(limit=5)
            prices = [p["price"] for p in response.json()["products"]]

        expected_sorted = sorted(prices, reverse=True)
        is_sorted_desc = (prices == expected_sorted)
        with allure.step("Проверка сортировки по убыванию цены (DESC)"):
            assert is_sorted_desc, (
                f"Ошибка сортировки: Ожидался порядок по убыванию цены {expected_sorted}, но получен {prices}"
            )

    @allure.story("Целостность данных и состояние")
    @allure.title("[ДЕФЕКТ] Нарушение целостности: Цена бронирования изменилась после сохранения")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.api
    @pytest.mark.intentional_failure
    def test_fail_price_integrity_after_creation(self, created_booking: BookingResponse):
        actual_price = created_booking.booking.totalprice
        booking_id = created_booking.bookingid
        with allure.step(f"Сверка сохраненной цены бронирования #{booking_id}"):
            assert actual_price == 77777, (
                f"Нарушение целостности данных: Цена бронирования #{booking_id} равна ${actual_price}, ожидалось $77777"
            )

    @allure.story("HTTP Методы")
    @allure.title("[ДЕФЕКТ] Неподдерживаемый метод: Ожидался статус 405 Method Not Allowed")
    @allure.severity(allure.severity_level.MINOR)
    @pytest.mark.api
    @pytest.mark.intentional_failure
    def test_fail_method_not_allowed_assertion(self, jsonplaceholder_client: JsonPlaceholderClient):
        with allure.step("Отправка GET на эндпоинт /users/1"):
            response = jsonplaceholder_client.get_user(user_id=1)

        status_code = response.status_code
        with allure.step("Проверка запрета метода (ожидаем HTTP 405)"):
            assert status_code == 405, (
                f"Ошибка обработки метода: Ожидался HTTP 405 Method Not Allowed, но получен HTTP {status_code}"
            )

    @allure.story("Логика дат и диапазонов")
    @allure.title("[ДЕФЕКТ] Логическая ошибка: Дата выезда раньше даты заезда")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.api
    @pytest.mark.intentional_failure
    def test_fail_checkout_before_checkin_logic(self, created_booking: BookingResponse):
        dates = created_booking.booking.bookingdates
        checkin, checkout = dates.checkin, dates.checkout
        with allure.step(f"Проверка хронологии дат: заезд ({checkin}) -> выезд ({checkout})"):
            is_valid_chronology = (checkout < checkin)
            assert is_valid_chronology, (
                f"Логический дефект дат: Дата выезда ({checkout}) не может быть раньше даты заезда ({checkin})"
            )
