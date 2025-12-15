from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services import availability_service
from app.core.auth import get_current_admin
from app.core.csrf import csrf_protect
from app.core.audit import log_action
from datetime import datetime

router = APIRouter(dependencies=[Depends(get_current_admin)])


@router.post("", summary="Yeni dönem ekle veya aç/kapat")
def create_or_toggle(payload: dict, db: Session = Depends(get_db), _=Depends(csrf_protect), admin=Depends(get_current_admin)):
    required = ["title", "starts_at", "ends_at"]
    if any(k not in payload for k in required):
        raise HTTPException(status_code=400, detail="validation_error")
    period = availability_service.create_period(
        db,
        title=payload["title"],
        starts_at=datetime.fromisoformat(payload["starts_at"]),
        ends_at=datetime.fromisoformat(payload["ends_at"]),
        is_open=payload.get("is_open", True),
    )
    log_action(db, admin, "create", "availability_period", str(period.id), {"title": period.title})
    return {"id": str(period.id), "is_open": period.is_open}


@router.patch("/{period_id}", summary="Dönem güncelle")
def update_period(period_id: str, payload: dict, db: Session = Depends(get_db), _=Depends(csrf_protect), admin=Depends(get_current_admin)):
    updates = {}
    for key in ["title", "is_open"]:
        if key in payload:
            updates[key] = payload[key]
    for key in ["starts_at", "ends_at"]:
        if key in payload:
            updates[key] = datetime.fromisoformat(payload[key])
    period = availability_service.update_period(db, period_id, **updates)
    if not period:
        raise HTTPException(status_code=404, detail="not_found")
    log_action(db, admin, "update", "availability_period", str(period.id), {"fields": list(payload.keys())})
    return {"id": str(period.id), "updated": True}
