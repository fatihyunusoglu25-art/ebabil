from fastapi import APIRouter
from app.api.public import products, availability, orders, payments

public_router = APIRouter()
public_router.include_router(availability.router, prefix="/availability", tags=["availability"])
public_router.include_router(products.router, prefix="/products", tags=["products"])
public_router.include_router(orders.router, prefix="/orders", tags=["orders"])
public_router.include_router(payments.router, prefix="/payments", tags=["payments"])
