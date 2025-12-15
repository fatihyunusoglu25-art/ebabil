from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models import Payment, Order, PaymentStatusEnum, OrderStatusEnum
from decimal import Decimal
import uuid
from app.utils.iyzico_signature import verify_signature


def init_payment(db: Session, order_id: str, idempotency_key: str):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="order_not_found")
    if order.status not in [OrderStatusEnum.CREATED, OrderStatusEnum.CANCELLED]:
        raise HTTPException(status_code=400, detail="order_not_payable")
    if db.query(Payment).filter(Payment.idempotency_key == idempotency_key).first():
        raise HTTPException(status_code=409, detail="duplicate_idempotency_key")

    payment = Payment(
        order=order,
        provider="iyzico",
        provider_tx_id=None,
        status=PaymentStatusEnum.INITIATED,
        amount=Decimal(order.total_amount),
        idempotency_key=idempotency_key,
    )
    db.add(payment)
    db.commit()
    db.refresh(payment)

    return {
        "payment": payment,
        "redirect_url": "https://sandbox-iyzico/checkout",
        "checkout_form_content": "<token_or_form>",
    }


def handle_webhook(db: Session, payload: dict):
    order_id = payload.get("basketId")
    status = payload.get("status")
    provider_tx_id = payload.get("paymentId")
    signature = payload.get("signature") or payload.get("token")
    if not verify_signature(payload, signature):
        raise HTTPException(status_code=401, detail="invalid_signature")

    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="order_not_found")

    payment = (
        db.query(Payment)
        .filter(Payment.order_id == order.id, Payment.provider == "iyzico")
        .order_by(Payment.created_at.desc())
        .first()
    )
    if not payment:
        raise HTTPException(status_code=400, detail="payment_not_found")

    if payment.provider_tx_id == provider_tx_id and payment.status == PaymentStatusEnum.SUCCESS:
        return payment  # idempotent return

    if status != "success":
        payment.status = PaymentStatusEnum.FAILED
        db.commit()
        db.refresh(payment)
        return payment

    # amount eşleşmesi
    incoming_amount = Decimal(str(payload.get("paidPrice") or payload.get("price") or payment.amount))
    if incoming_amount != payment.amount:
        payment.status = PaymentStatusEnum.FAILED
        db.commit()
        db.refresh(payment)
        raise HTTPException(status_code=400, detail="amount_mismatch")

    payment.provider_tx_id = provider_tx_id
    payment.status = PaymentStatusEnum.SUCCESS
    order.status = OrderStatusEnum.PAID
    db.commit()
    db.refresh(payment)
    db.refresh(order)
    return payment
