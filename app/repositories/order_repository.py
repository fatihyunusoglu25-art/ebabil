from sqlalchemy.orm import Session
from app.models import Order


def get_order(db: Session, order_id: str):
    return db.query(Order).filter(Order.id == order_id).first()
