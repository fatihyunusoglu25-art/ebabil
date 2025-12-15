from pydantic import BaseModel
from typing import List, Optional


class AdminOrderItem(BaseModel):
    product_name: str
    quantity: int
    unit_price: float
    subtotal: float

    class Config:
        orm_mode = True


class AdminOrderSummary(BaseModel):
    id: str
    order_number: str
    status: str
    total_amount: float
    customer_name: str
    created_at: str

    class Config:
        orm_mode = True


class AdminOrderDetail(BaseModel):
    id: str
    order_number: str
    status: str
    total_amount: float
    customer_name: str
    phone: str
    email: str
    address: str
    lead_time_note: str
    items: List[AdminOrderItem]
    payments: list
    shipments: list
    created_at: str

    class Config:
        orm_mode = True


class AdminPaymentRecord(BaseModel):
    id: str
    order_id: str
    provider: str
    provider_tx_id: Optional[str] = None
    status: str
    amount: float
    created_at: str

    class Config:
        orm_mode = True
