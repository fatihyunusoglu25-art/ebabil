from sqlalchemy.orm import Session
from fastapi import HTTPException
from datetime import datetime
from app.models import Shipment, Order, OrderStatusEnum


def add_shipment(db: Session, order_id: str, tracking_number: str, carrier: str | None = None, shipped_at: datetime | None = None):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="not_found")
    if order.status not in [OrderStatusEnum.PAID, OrderStatusEnum.IN_PRODUCTION, OrderStatusEnum.SHIPPED]:
        raise HTTPException(status_code=400, detail="invalid_transition")

    shipment = Shipment(
        order=order,
        tracking_number=tracking_number,
        carrier=carrier,
        shipped_at=shipped_at or datetime.utcnow(),
    )
    db.add(shipment)
    if order.status == OrderStatusEnum.IN_PRODUCTION:
        order.status = OrderStatusEnum.SHIPPED
    db.commit()
    db.refresh(shipment)
    db.refresh(order)
    return shipment
