from fastapi import APIRouter
from app.api.admin import auth, products, availability, orders, shipments, payments

admin_router = APIRouter()
admin_router.include_router(auth.router, tags=["admin-auth"])
admin_router.include_router(products.router, prefix="/products", tags=["admin-products"])
admin_router.include_router(availability.router, prefix="/availability", tags=["admin-availability"])
admin_router.include_router(orders.router, prefix="/orders", tags=["admin-orders"])
admin_router.include_router(shipments.router, prefix="/orders", tags=["admin-shipments"])
admin_router.include_router(payments.router, prefix="/payments", tags=["admin-payments"])
