from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services import availability_service
from app.schemas import AvailabilityStatus

router = APIRouter()


@router.get("", summary="Aktif dönem ve açık/kapalı bilgisi", response_model=AvailabilityStatus)
def get_availability(db: Session = Depends(get_db)):
    data = availability_service.get_current(db)
    period = data["period"]
    return {
        "is_open": data["is_open"],
        "message": data["message"],
        "period": {
            "id": str(period.id),
            "starts_at": period.starts_at.isoformat(),
            "ends_at": period.ends_at.isoformat(),
        }
        if period
        else None,
    }
