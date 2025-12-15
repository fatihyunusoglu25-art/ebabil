from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models import (
    Order,
    OrderItem,
    Product,
    AvailabilityPeriod,
    OrderStatusEnum,
)
from app.utils.order_number import generate_order_number
from decimal import Decimal
from datetime import datetime
from app.utils.validation import validate_phone, validate_length, validate_email, ensure_positive

LEAD_TIME_TEXT = "Sipariş üzerine hazırlanır · 10–14 gün"


def create_order(db: Session, items: list[dict], customer: dict):
    if not items:
        raise HTTPException(status_code=400, detail="validation_error")

    # Müşteri alan validasyonları
    validate_length(customer.get("name", ""), "name", 2, 200)
    validate_phone(customer.get("phone", ""))
    validate_email(customer.get("email", ""))
    validate_length(customer.get("address", ""), "address", 10, 500)

    now = datetime.utcnow()
    period = (
        db.query(AvailabilityPeriod)
        .filter(AvailabilityPeriod.starts_at <= now, AvailabilityPeriod.ends_at >= now, AvailabilityPeriod.is_open == True)  # noqa: E712
        .order_by(AvailabilityPeriod.starts_at.desc())
        .first()
    )
    if not period:
        raise HTTPException(status_code=400, detail="availability_closed")

    product_ids = [i["product_id"] for i in items]
    products = db.query(Product).filter(Product.id.in_(product_ids), Product.is_active == True).all()  # noqa: E712
    product_map = {str(p.id): p for p in products}

    if len(product_map) != len(product_ids):
        raise HTTPException(status_code=400, detail="validation_error")

    order_number = generate_order_number()
    order = Order(
        order_number=order_number,
        customer_name=customer["name"],
        phone=customer["phone"],
        email=customer["email"],
        address=customer["address"],
        lead_time_note=LEAD_TIME_TEXT,
        status=OrderStatusEnum.CREATED,
        total_amount=Decimal("0.00"),
        currency="TRY",
        availability_period=period,
    )
    db.add(order)

    total = Decimal("0.00")
    for item in items:
        product = product_map[item["product_id"]]
        quantity = int(item.get("quantity", 1))
        if quantity <= 0:
            raise HTTPException(status_code=400, detail="quantity_must_be_positive")
        unit_price = ensure_positive(product.price, "price")
        subtotal = Decimal(str(unit_price)) * quantity
        total += subtotal
        order_item = OrderItem(
            order=order,
            product=product,
            product_name_snapshot=product.name,
            unit_price=product.price,
            quantity=quantity,
            subtotal=subtotal,
        )
        db.add(order_item)

    order.total_amount = total
    db.commit()
    db.refresh(order)
    return order


def transition_status(db: Session, order_id: str, new_status: str):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="not_found")

    allowed = {
        OrderStatusEnum.CREATED: [OrderStatusEnum.PAID, OrderStatusEnum.CANCELLED],
        OrderStatusEnum.PAID: [OrderStatusEnum.IN_PRODUCTION, OrderStatusEnum.CANCELLED],
        OrderStatusEnum.IN_PRODUCTION: [OrderStatusEnum.SHIPPED],
        OrderStatusEnum.SHIPPED: [OrderStatusEnum.DELIVERED],
        OrderStatusEnum.DELIVERED: [],
        OrderStatusEnum.CANCELLED: [],
    }

    if new_status not in allowed.get(order.status, []):
        raise HTTPException(status_code=400, detail="invalid_transition")

    order.status = new_status
    db.commit()
    db.refresh(order)
    return order
