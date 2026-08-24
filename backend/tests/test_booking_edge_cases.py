import allure
import pytest
from backend.api_clients.restful_booker_client import RestfulBookerClient
from backend.models.booking_models import BookingData, BookingDates, BookingResponse
from backend.data.data_generator import TestDataFactory

@allure.epic("Backend API")
@allure.feature("Restful Booker Security & Edge Cases")
class TestBookingEdgeCasesSuite:

    @allure.story("Boundary & Special Characters")
    @allure.title("Создание бронирования с Unicode, кириллицей и спецсимволами в имени")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.api
    @pytest.mark.crud
    @pytest.mark.parametrize("firstname,lastname", [
        ("Александр", "Пушкин"),
        ("Jean-Luc", "Picard-O'Connor"),
        ("🚀 Super Tester 🎉", "🤖 Auto Bot"),
        ("<script>alert('xss')</script>", "O'Reilly")
    ])
    def test_create_booking_with_special_characters(
        self,
        booker_client: RestfulBookerClient,
        auth_token: str,
        firstname: str,
        lastname: str
    ):
        data = TestDataFactory.generate_booking_data(firstname=firstname, lastname=lastname)

        with allure.step(f"Создание бронирования с именем: '{firstname}' '{lastname}'"):
            response = booker_client.create_booking(data)

        with allure.step("Проверка успешного создания (200 OK)"):
            assert response.status_code == 200

        with allure.step("Валидация сохранения специальных символов"):
            created = BookingResponse.model_validate(response.json())
            assert created.booking.firstname == firstname
            assert created.booking.lastname == lastname

        # Cleanup
        booker_client.delete_booking(created.bookingid, token=auth_token)

    @allure.story("Boundary Values")
    @allure.title("Граничные значения цен (0 и 1,000,000)")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.api
    @pytest.mark.crud
    @pytest.mark.parametrize("price", [0, 1_000_000])
    def test_create_booking_boundary_prices(
        self,
        booker_client: RestfulBookerClient,
        auth_token: str,
        price: int
    ):
        data = TestDataFactory.generate_booking_data(totalprice=price)

        with allure.step(f"Создание бронирования с ценой {price}"):
            response = booker_client.create_booking(data)

        with allure.step("Проверка статус-кода 200 OK"):
            assert response.status_code == 200
            created = BookingResponse.model_validate(response.json())
            assert created.booking.totalprice == price

        # Cleanup
        booker_client.delete_booking(created.bookingid, token=auth_token)

    @allure.story("Content Negotiation")
    @allure.title("Проверка заголовка Accept: application/xml и структуры XML ответа")
    @allure.severity(allure.severity_level.MINOR)
    @pytest.mark.api
    def test_content_negotiation_xml(
        self,
        booker_client: RestfulBookerClient,
        created_booking: BookingResponse
    ):
        booking_id = created_booking.bookingid
        with allure.step(f"Запрос бронирования #{booking_id} с заголовком Accept: application/xml"):
            response = booker_client.get(f"booking/{booking_id}", headers={"Accept": "application/xml"})

        with allure.step("Проверка статус-кода 200 OK и структуры XML"):
            assert response.status_code == 200
            assert "<?xml" in response.text
            assert "<booking>" in response.text
            assert f"<firstname>{created_booking.booking.firstname}</firstname>" in response.text
