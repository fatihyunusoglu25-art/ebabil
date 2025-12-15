from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services import shipment_service
from app.core.auth import get_current_admin
from datetime import datetime
from app.core.csrf import csrf_protect
from app.core.audit import log_action

router = APIRouter(dependencies=[Depends(get_current_admin)])


@router.post("/{order_id}/shipment", summary="Kargo takip ekle")
def add_shipment(order_id: str, payload: dict, db: Session = Depends(get_db), _=Depends(csrf_protect), admin=Depends(get_current_admin)):
    if "tracking_number" not in payload:
        raise HTTPException(status_code=400, detail="validation_error")
    shipped_at = datetime.fromisoformat(payload["shipped_at"]) if payload.get("shipped_at") else None
    shipment = shipment_service.add_shipment(
        db,
        order_id=order_id,
        tracking_number=payload["tracking_number"],
        carrier=payload.get("carrier"),
        shipped_at=shipped_at,
    )
    log_action(db, admin, "add_shipment", "order", order_id, {"tracking_number": shipment.tracking_number})
    return {"order_id": order_id, "tracking_number": shipment.tracking_number}
