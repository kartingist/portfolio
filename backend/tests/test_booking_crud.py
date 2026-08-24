import allure
import pytest
from backend.api_clients.restful_booker_client import RestfulBookerClient
from backend.models.booking_models import BookingData, BookingResponse
from backend.data.data_generator import TestDataFactory

@allure.epic("Бэкенд API")
@allure.feature("Управление бронированиями (CRUD)")
class TestBookingCrudSuite:

    @allure.story("Создание бронирования (Create)")
    @allure.title("Создание нового бронирования с валидными данными")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.api
    @pytest.mark.crud
    @pytest.mark.smoke
    def test_create_booking_positive(self, booker_client: RestfulBookerClient, booking_data: BookingData, auth_token: str):
        with allure.step("Отправка POST запроса на создание бронирования"):
            response = booker_client.create_booking(booking_data)

        with allure.step("Проверка статус-кода 200 OK"):
            assert response.status_code == 200

        with allure.step("Валидация контракта ответа через Pydantic"):
            created = BookingResponse.model_validate(response.json())
            assert created.bookingid > 0
            assert created.booking.firstname == booking_data.firstname
            assert created.booking.lastname == booking_data.lastname
            assert created.booking.totalprice == booking_data.totalprice
            assert created.booking.depositpaid == booking_data.depositpaid
            assert created.booking.bookingdates.checkin == booking_data.bookingdates.checkin
            assert created.booking.bookingdates.checkout == booking_data.bookingdates.checkout

        # Cleanup
        booker_client.delete_booking(created.bookingid, token=auth_token)

    @allure.story("Чтение бронирования (Read)")
    @allure.title("Получение данных существующего бронирования по ID")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.api
    @pytest.mark.crud
    @pytest.mark.smoke
    def test_get_booking_by_id(self, booker_client: RestfulBookerClient, created_booking: BookingResponse):
        booking_id = created_booking.bookingid
        
        with allure.step(f"Запрос данных бронирования #{booking_id}"):
            response = booker_client.get_booking(booking_id)

        with allure.step("Проверка статус-кода 200 OK"):
            assert response.status_code == 200

        with allure.step("Сверка полученных данных с исходными"):
            booking = BookingData.model_validate(response.json())
            assert booking.firstname == created_booking.booking.firstname
            assert booking.lastname == created_booking.booking.lastname
            assert booking.totalprice == created_booking.booking.totalprice

    @allure.story("Обновление бронирования (Update)")
    @allure.title("Полное обновление бронирования (PUT)")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.api
    @pytest.mark.crud
    def test_full_update_booking(
        self,
        booker_client: RestfulBookerClient,
        created_booking: BookingResponse,
        auth_token: str
    ):
        booking_id = created_booking.bookingid
        updated_payload = TestDataFactory.generate_booking_data(
            firstname="ОбновленноеИмя",
            lastname="ОбновленнаяФамилия",
            totalprice=9999,
            additionalneeds="VIP Сервис"
        )

        with allure.step(f"Отправка PUT запроса для бронирования #{booking_id}"):
            response = booker_client.update_booking(booking_id, updated_payload, token=auth_token)

        with allure.step("Проверка успешного обновления (200 OK)"):
            assert response.status_code == 200

        with allure.step("Проверка обновленных полей"):
            updated_booking = BookingData.model_validate(response.json())
            assert updated_booking.firstname == "ОбновленноеИмя"
            assert updated_booking.lastname == "ОбновленнаяФамилия"
            assert updated_booking.totalprice == 9999
            assert updated_booking.additionalneeds == "VIP Сервис"

    @allure.story("Обновление бронирования (Update)")
    @allure.title("Частичное обновление бронирования (PATCH)")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.api
    @pytest.mark.crud
    def test_partial_update_booking(
        self,
        booker_client: RestfulBookerClient,
        created_booking: BookingResponse,
        auth_token: str
    ):
        booking_id = created_booking.bookingid
        patch_data = {"firstname": "ПатченноеИмя", "totalprice": 450}

        with allure.step(f"Отправка PATCH запроса для бронирования #{booking_id}"):
            response = booker_client.partial_update_booking(booking_id, patch_data, token=auth_token)

        with allure.step("Проверка успешного ответа (200 OK)"):
            assert response.status_code == 200

        with allure.step("Проверка обновленных полей при сохранении остальных"):
            patched_booking = BookingData.model_validate(response.json())
            assert patched_booking.firstname == "ПатченноеИмя"
            assert patched_booking.totalprice == 450
            assert patched_booking.lastname == created_booking.booking.lastname

    @allure.story("Удаление бронирования (Delete)")
    @allure.title("Удаление бронирования и проверка отсутствия (DELETE + GET 404)")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.api
    @pytest.mark.crud
    @pytest.mark.smoke
    def test_delete_booking_and_verify_404(
        self,
        booker_client: RestfulBookerClient,
        auth_token: str
    ):
        data = TestDataFactory.generate_booking_data()
        create_resp = booker_client.create_booking(data)
        booking_id = create_resp.json()["bookingid"]

        with allure.step(f"Удаление бронирования #{booking_id}"):
            del_resp = booker_client.delete_booking(booking_id, token=auth_token)
            assert del_resp.status_code == 201, f"Ожидался статус 201 Created при удалении, получен {del_resp.status_code}"

        with allure.step(f"Попытка запросить удаленное бронирование #{booking_id}"):
            get_resp = booker_client.get_booking(booking_id)
            assert get_resp.status_code == 404, f"Ожидался статус 404 Not Found, получен {get_resp.status_code}"

    @allure.story("Удаление бронирования (Delete)")
    @allure.title("Попытка удаления без токена авторизации (403 Forbidden)")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.api
    @pytest.mark.negative
    @pytest.mark.auth
    def test_delete_booking_unauthorized(
        self,
        booker_client: RestfulBookerClient,
        created_booking: BookingResponse
    ):
        with allure.step(f"Попытка удаления бронирования #{created_booking.bookingid} с пустым токеном"):
            del_resp = booker_client.delete_booking(created_booking.bookingid, token="")

        with allure.step("Проверка запрета доступа (403 Forbidden)"):
            assert del_resp.status_code == 403
