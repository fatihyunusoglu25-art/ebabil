from sqlalchemy.orm import Session
from app.models import AvailabilityPeriod
from datetime import datetime


DEFAULT_MESSAGE_OPEN = "Bu dönem için açık."
DEFAULT_MESSAGE_CLOSED = "Bu dönem için kapalı."


def get_current(db: Session):
    now = datetime.utcnow()
    period = (
        db.query(AvailabilityPeriod)
        .filter(AvailabilityPeriod.starts_at <= now, AvailabilityPeriod.ends_at >= now)
        .order_by(AvailabilityPeriod.starts_at.desc())
        .first()
    )
    if period and period.is_open:
        return {"is_open": True, "message": DEFAULT_MESSAGE_OPEN, "period": period}
    return {"is_open": False, "message": DEFAULT_MESSAGE_CLOSED, "period": period}


def create_period(db: Session, title: str, starts_at: datetime, ends_at: datetime, is_open: bool = True):
    period = AvailabilityPeriod(
        title=title,
        starts_at=starts_at,
        ends_at=ends_at,
        is_open=is_open,
    )
    db.add(period)
    db.commit()
    db.refresh(period)
    return period


def update_period(db: Session, period_id: str, **kwargs):
    period = db.query(AvailabilityPeriod).filter(AvailabilityPeriod.id == period_id).first()
    if not period:
        return None
    for key, value in kwargs.items():
        if hasattr(period, key) and value is not None:
            setattr(period, key, value)
    db.commit()
    db.refresh(period)
    return period
