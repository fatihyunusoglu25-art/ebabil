from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services import order_service
from app.schemas import OrderCreate, OrderResponse
from app.core.rate_limit import rate_limiter

router = APIRouter()


@router.post("", summary="Sipariş oluştur", response_model=OrderResponse, dependencies=[Depends(rate_limiter(limit=5, window_seconds=60, scope="orders_create"))])
def create_order(payload: OrderCreate, db: Session = Depends(get_db)):
    order = order_service.create_order(db, [i.dict() for i in payload.items], payload.customer.dict())
    return OrderResponse(
        order_id=str(order.id),
        order_number=order.order_number,
        status=order.status,
        total=float(order.total_amount),
        lead_time=order.lead_time_note,
    )
