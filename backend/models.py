from pydantic import BaseModel, Field
from typing import List, Optional

class Product(BaseModel):
    name: str
    description: str
    price: float
    category: str
    stock: int
    image_url: str
    rating: float = 4.5

    
class User(BaseModel):
    username: str
    email: str
    password: str
    role: str = "customer"