from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.auth import get_current_admin
from app.models import Payment, Order
from app.schemas import AdminPaymentRecord
from typing import List
from app.core.audit import log_action

router = APIRouter(dependencies=[Depends(get_current_admin)])


@router.get("", summary="Ödeme kayıtları listesi", response_model=List[AdminPaymentRecord])
def list_payments(
    status: str | None = None,
    order_number: str | None = None,
    provider: str | None = None,
    limit: int = 50,
    offset: int = 0,
    db: Session = Depends(get_db),
    admin=Depends(get_current_admin),
):
    limit = max(1, min(limit, 200))
    offset = max(0, offset)

    query = db.query(Payment).join(Order)
    if status:
        query = query.filter(Payment.status == status)
    if order_number:
        query = query.filter(Order.order_number.ilike(f"%{order_number}%"))
    if provider:
        query = query.filter(Payment.provider == provider)

    payments = query.order_by(Payment.created_at.desc()).limit(limit).offset(offset).all()
    return [
        AdminPaymentRecord(
            id=str(p.id),
            order_id=str(p.order_id),
            provider=p.provider,
            provider_tx_id=p.provider_tx_id,
            status=p.status,
            amount=float(p.amount),
            created_at=p.created_at.isoformat(),
        )
        for p in payments
    ]


@router.get("/{payment_id}", summary="Ödeme detayı", response_model=AdminPaymentRecord)
def payment_detail(payment_id: str, db: Session = Depends(get_db), admin=Depends(get_current_admin)):
    payment = db.query(Payment).filter(Payment.id == payment_id).first()
    if not payment:
        raise HTTPException(status_code=404, detail="not_found")
    log_action(db, admin, "view", "payment", str(payment.id))
    return AdminPaymentRecord(
        id=str(payment.id),
        order_id=str(payment.order_id),
        provider=payment.provider,
        provider_tx_id=payment.provider_tx_id,
        status=payment.status,
        amount=float(payment.amount),
        created_at=payment.created_at.isoformat(),
    )
