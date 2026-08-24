from datetime import datetime, timedelta
from faker import Faker
from backend.models.booking_models import BookingData, BookingDates
from backend.models.jsonplaceholder_models import CreateUserPayload

# Инициализация генератора реалистичных данных Faker
fake = Faker("ru_RU")

class TestDataFactory:
    """
    Фабрика генерации тестовых данных для API и UI автотестов.
    """
    @staticmethod
    def generate_booking_data(
        firstname: str = None,
        lastname: str = None,
        totalprice: int = None,
        depositpaid: bool = None,
        days_stay: int = 5,
        additionalneeds: str = None
    ) -> BookingData:
        """Генерация данных для бронирования отеля"""
        checkin_date = datetime.now() + timedelta(days=fake.random_int(min=1, max=30))
        checkout_date = checkin_date + timedelta(days=days_stay)

        return BookingData(
            firstname=firstname or fake.first_name(),
            lastname=lastname or fake.last_name(),
            totalprice=totalprice if totalprice is not None else fake.random_int(min=50, max=1500),
            depositpaid=depositpaid if depositpaid is not None else fake.boolean(),
            bookingdates=BookingDates(
                checkin=checkin_date.strftime("%Y-%m-%d"),
                checkout=checkout_date.strftime("%Y-%m-%d")
            ),
            additionalneeds=additionalneeds or fake.random_element(
                elements=["Завтрак включен", "Поздний выезд", "Трансфер из аэропорта", "Дополнительная кровать", "Вид на море"]
            )
        )

    @staticmethod
    def generate_user_data() -> CreateUserPayload:
        """Генерация данных нового пользователя"""
        return CreateUserPayload(
            name=fake.name(),
            username=fake.user_name(),
            email=fake.email(),
            phone=fake.phone_number(),
            website=fake.domain_name()
        )
