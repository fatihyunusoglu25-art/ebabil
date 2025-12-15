from pydantic import BaseModel, HttpUrl
from typing import Optional, List
from enum import Enum


class CategoryEnum(str, Enum):
    cuzdan = "cuzdan"
    kartlik = "kartlik"
    kilif = "koltuk-alti-silah-kilifi"


class ProductImage(BaseModel):
    url: HttpUrl | str
    alt: Optional[str] = None
    sort_order: int = 0

    class Config:
        orm_mode = True


class ProductListItem(BaseModel):
    id: str
    name: str
    slug: str
    price: float
    hero_image: Optional[str] = None
    category: CategoryEnum

    class Config:
        orm_mode = True


class ProductDetail(BaseModel):
    id: str
    name: str
    slug: str
    price: float
    lead_time: str = "Sipariş üzerine hazırlanır · 10–14 gün"
    images: List[ProductImage] = []
    short_story: Optional[str] = None
    leather_type: Optional[str] = None
    dimensions: Optional[str] = None
    usage: Optional[str] = None
    care: Optional[str] = None
    category: CategoryEnum

    class Config:
        orm_mode = True
