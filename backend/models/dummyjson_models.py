from pydantic import BaseModel, ConfigDict, Field
from typing import List, Optional

class ProductItem(BaseModel):
    """Схема единичного товара в каталоге"""
    model_config = ConfigDict(extra="ignore")
    id: int = Field(description="ID товара")
    title: str = Field(description="Название товара")
    description: str = Field(description="Описание товара")
    category: str = Field(description="Категория")
    price: float = Field(description="Цена")
    discountPercentage: Optional[float] = Field(default=None, description="Процент скидки")
    rating: Optional[float] = Field(default=None, description="Рейтинг товара")
    stock: Optional[int] = Field(default=None, description="Остаток на складе")
    brand: Optional[str] = Field(default=None, description="Бренд")
    thumbnail: Optional[str] = Field(default=None, description="Ссылка на превью")

class ProductListResponse(BaseModel):
    """Схема списка товаров с пагинацией"""
    model_config = ConfigDict(extra="ignore")
    products: List[ProductItem] = Field(description="Список товаров")
    total: int = Field(description="Всего товаров в базе")
    skip: int = Field(description="Количество пропущенных записей")
    limit: int = Field(description="Лимит на страницу")

class AuthLoginRequest(BaseModel):
    """Схема запроса входа пользователя"""
    username: str
    password: str
    expiresInMins: Optional[int] = 60

class AuthLoginResponse(BaseModel):
    """Схема ответа при успешном входе с JWT токенами"""
    model_config = ConfigDict(extra="ignore")
    id: int
    username: str
    email: str
    firstName: str
    lastName: str
    gender: str
    image: Optional[str] = None
    token: Optional[str] = None
    accessToken: Optional[str] = None
    refreshToken: Optional[str] = None
