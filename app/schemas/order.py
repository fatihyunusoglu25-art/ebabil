from pydantic import BaseModel, EmailStr, conint
from typing import List


class OrderItemCreate(BaseModel):
    product_id: str
    quantity: conint(ge=1) = 1


class CustomerInfo(BaseModel):
    name: str
    phone: str
    email: EmailStr
    address: str


class OrderCreate(BaseModel):
    items: List[OrderItemCreate]
    customer: CustomerInfo


class OrderResponse(BaseModel):
    order_id: str
    order_number: str
    status: str
    total: float
    lead_time: str
