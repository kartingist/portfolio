from pydantic import BaseModel, ConfigDict, EmailStr, Field
from typing import Optional, Dict, Any

class GeoLocation(BaseModel):
    """Географические координаты"""
    model_config = ConfigDict(extra="ignore")
    lat: str
    lng: str

class Address(BaseModel):
    """Почтовый адрес пользователя"""
    model_config = ConfigDict(extra="ignore")
    street: str
    suite: str
    city: str
    zipcode: str
    geo: Optional[GeoLocation] = None

class Company(BaseModel):
    """Информация о компании работодателя"""
    model_config = ConfigDict(extra="ignore")
    name: str
    catchPhrase: Optional[str] = None
    bs: Optional[str] = None

class UserItem(BaseModel):
    """Схема профиля пользователя"""
    model_config = ConfigDict(extra="ignore")
    id: int
    name: str
    username: str
    email: EmailStr
    address: Optional[Address] = None
    phone: Optional[str] = None
    website: Optional[str] = None
    company: Optional[Company] = None

class CreateUserPayload(BaseModel):
    """Схема создания пользователя"""
    model_config = ConfigDict(extra="ignore")
    name: str
    username: str
    email: str
    phone: Optional[str] = None
    website: Optional[str] = None

class CreateUserResponse(CreateUserPayload):
    """Схема ответа после создания пользователя"""
    id: int

class PostItem(BaseModel):
    """Схема публикации (поста)"""
    model_config = ConfigDict(extra="ignore")
    userId: int
    id: int
    title: str
    body: str
