from pydantic import BaseModel, Field, ConfigDict
from typing import Optional

class BookingDates(BaseModel):
    """Даты заезда и выезда"""
    model_config = ConfigDict(extra="ignore")
    checkin: str = Field(description="Дата заезда в формате YYYY-MM-DD")
    checkout: str = Field(description="Дата выезда в формате YYYY-MM-DD")

class BookingData(BaseModel):
    """Основные данные бронирования"""
    model_config = ConfigDict(extra="ignore")
    firstname: str = Field(description="Имя гостя")
    lastname: str = Field(description="Фамилия гостя")
    totalprice: int = Field(description="Общая стоимость")
    depositpaid: bool = Field(description="Флаг внесения депозита")
    bookingdates: BookingDates = Field(description="Даты проживания")
    additionalneeds: Optional[str] = Field(default=None, description="Дополнительные пожелания")

class BookingResponse(BaseModel):
    """Схема ответа при создании бронирования"""
    model_config = ConfigDict(extra="ignore")
    bookingid: int = Field(description="Уникальный идентификатор брони")
    booking: BookingData = Field(description="Данные созданной брони")

class BookingIdItem(BaseModel):
    """Элемент списка идентификаторов бронирований"""
    model_config = ConfigDict(extra="ignore")
    bookingid: int

class AuthRequest(BaseModel):
    """Схема запроса авторизации"""
    username: str = "admin"
    password: str = "password123"

class AuthResponse(BaseModel):
    """Схема ответа авторизации"""
    token: Optional[str] = None
    reason: Optional[str] = None
