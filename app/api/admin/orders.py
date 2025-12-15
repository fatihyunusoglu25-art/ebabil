from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.services import order_service
from app.core.auth import get_current_admin
from app.models import Order
from app.schemas import AdminOrderSummary, AdminOrderDetail, AdminOrderItem, AdminPaymentRecord
from app.core.csrf import csrf_protect
from app.core.audit import log_action


router = APIRouter(dependencies=[Depends(get_current_admin)])


@router.get("", summary="Sipariş listesi", response_model=List[AdminOrderSummary])
def list_orders(
    status: str | None = None,
    q: str | None = None,
    limit: int = 20,
    offset: int = 0,
    db: Session = Depends(get_db),
):
    limit = max(1, min(limit, 100))
    offset = max(0, offset)
    query = db.query(Order)
    if status:
        query = query.filter(Order.status == status)
    if q:
        like = f"%{q}%"
        query = query.filter(
            (Order.customer_name.ilike(like))
            | (Order.order_number.ilike(like))
            | (Order.email.ilike(like))
        )
    orders = query.order_by(Order.created_at.desc()).limit(limit).offset(offset).all()
    return [
        AdminOrderSummary(
            id=str(o.id),
            order_number=o.order_number,
            status=o.status,
            total_amount=float(o.total_amount),
            customer_name=o.customer_name,
            created_at=o.created_at.isoformat(),
        )
        for o in orders
    ]


@router.get("/{order_id}", summary="Sipariş detay", response_model=AdminOrderDetail)
def get_order_detail(order_id: str, db: Session = Depends(get_db)):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="not_found")
    items = [
        AdminOrderItem(
            product_name=i.product_name_snapshot,
            quantity=i.quantity,
            unit_price=float(i.unit_price),
            subtotal=float(i.subtotal),
        )
        for i in order.items
    ]
    payments = [
        AdminPaymentRecord(
            id=str(p.id),
            order_id=str(order.id),
            provider=p.provider,
            provider_tx_id=p.provider_tx_id,
            status=p.status,
            amount=float(p.amount),
            created_at=p.created_at.isoformat(),
        )
        for p in order.payments
    ]
    shipments = [
        {
            "tracking_number": s.tracking_number,
            "carrier": s.carrier,
            "shipped_at": s.shipped_at.isoformat() if s.shipped_at else None,
            "delivered_at": s.delivered_at.isoformat() if s.delivered_at else None,
        }
        for s in order.shipments
    ]
    return AdminOrderDetail(
        id=str(order.id),
        order_number=order.order_number,
        status=order.status,
        total_amount=float(order.total_amount),
        customer_name=order.customer_name,
        phone=order.phone,
        email=order.email,
        address=order.address,
        lead_time_note=order.lead_time_note,
        items=items,
        payments=payments,
        shipments=shipments,
        created_at=order.created_at.isoformat(),
    )


@router.post("/{order_id}/status", summary="Sipariş durum güncelle")
def update_status(
    order_id: str,
    payload: dict,
    db: Session = Depends(get_db),
    _=Depends(csrf_protect),
    admin=Depends(get_current_admin),
):
    status = payload.get("status")
    if not status:
        raise HTTPException(status_code=400, detail="validation_error")
    order = order_service.transition_status(db, order_id, status)
    log_action(db, admin, "update_status", "order", str(order.id), {"new_status": status})
    return {"order_id": order_id, "status": order.status}
