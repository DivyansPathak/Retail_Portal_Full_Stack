from pydantic import BaseModel
from typing import Optional

class UserRegister(BaseModel):
    username: str
    email: str
    password: str
    role: str = "customer"

class UserLogin(BaseModel):
    email: str
    password: str
class Category(BaseModel):
    name: str
    image_url: str
class Product(BaseModel):
    name: str
    description: str
    price: float
    category: str
    stock: int
    image_url: str
    rating: float = 4.5

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    category: Optional[str] = None
    stock: Optional[int] = None
    image_url: Optional[str] = None