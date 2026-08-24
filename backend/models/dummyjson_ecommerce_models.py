from pydantic import BaseModel, ConfigDict, Field
from typing import List, Optional

class CartProductItem(BaseModel):
    """Позиция товара внутри корзины"""
    model_config = ConfigDict(extra="ignore")
    id: int = Field(description="ID товара")
    title: str = Field(description="Название")
    price: float = Field(description="Цена за единицу")
    quantity: int = Field(description="Количество")
    total: float = Field(description="Сумма без скидки")
    discountPercentage: Optional[float] = Field(default=None, description="Скидка в %")
    discountedTotal: Optional[float] = Field(default=None, description="Сумма со скидкой")
    thumbnail: Optional[str] = None

class CartItem(BaseModel):
    """Схема корзины покупателя"""
    model_config = ConfigDict(extra="ignore")
    id: int = Field(description="ID корзины")
    products: List[CartProductItem] = Field(description="Список товаров в корзине")
    total: float = Field(description="Итоговая сумма без скидок")
    discountedTotal: float = Field(description="Итоговая сумма со скидками")
    userId: int = Field(description="ID владельца корзины")
    totalProducts: int = Field(description="Всего уникальных товаров")
    totalQuantity: int = Field(description="Общее количество единиц товаров")

class CartListResponse(BaseModel):
    """Схема ответа со списком корзин"""
    model_config = ConfigDict(extra="ignore")
    carts: List[CartItem]
    total: int
    skip: int
    limit: int

class AddCartProductPayload(BaseModel):
    """Полезная нагрузка добавления единицы товара"""
    id: int
    quantity: int

class AddCartPayload(BaseModel):
    """Полезная нагрузка добавления новой корзины"""
    userId: int
    products: List[AddCartProductPayload]

class UserProfileMeResponse(BaseModel):
    """Схема ответа защищенного профиля пользователя (/auth/me)"""
    model_config = ConfigDict(extra="ignore")
    id: int
    username: str
    email: str
    firstName: str
    lastName: str
    gender: str
    image: Optional[str] = None
