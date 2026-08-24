import allure
import pytest
from typing import List
from backend.api_clients.restful_booker_client import RestfulBookerClient
from backend.models.booking_models import BookingResponse, BookingIdItem
from backend.data.data_generator import TestDataFactory

@allure.epic("Бэкенд API")
@allure.feature("Поиск и фильтрация бронирований")
class TestBookingFiltersSuite:

    @allure.story("Фильтрация по имени")
    @allure.title("Фильтрация бронирований по имени и фамилии")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.api
    @pytest.mark.crud
    def test_filter_booking_by_firstname_and_lastname(
        self,
        booker_client: RestfulBookerClient,
        auth_token: str
    ):
        unique_fname = f"ТестИмя{TestDataFactory.generate_booking_data().firstname}"
        unique_lname = f"ТестФамилия{TestDataFactory.generate_booking_data().lastname}"
        data = TestDataFactory.generate_booking_data(firstname=unique_fname, lastname=unique_lname)
        
        with allure.step("Создание целевого бронирования для поиска"):
            create_resp = booker_client.create_booking(data)
            assert create_resp.status_code == 200
            target_id = create_resp.json()["bookingid"]

        try:
            with allure.step(f"Запрос списка с фильтрами firstname={unique_fname}&lastname={unique_lname}"):
                filter_resp = booker_client.get_booking_ids(params={
                    "firstname": unique_fname,
                    "lastname": unique_lname
                })
                assert filter_resp.status_code == 200

            with allure.step("Проверка, что созданный ID присутствует в результатах"):
                results: List[dict] = filter_resp.json()
                id_list = [item["bookingid"] for item in results]
                assert target_id in id_list, f"Целевое бронирование #{target_id} не найдено в результатах поиска"
        finally:
            booker_client.delete_booking(target_id, token=auth_token)
