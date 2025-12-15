from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.auth import authenticate_admin
from app.core.security import create_access_token
from datetime import timedelta
from app.core.audit import log_action

router = APIRouter()


@router.post("/login", summary="Admin login")
def login(payload: dict, db: Session = Depends(get_db)):
    email = payload.get("email")
    password = payload.get("password")
    if not email or not password:
        raise HTTPException(status_code=400, detail="validation_error")
    admin = authenticate_admin(db, email, password)
    if not admin:
        raise HTTPException(status_code=401, detail="invalid_credentials")
    token = create_access_token({"sub": admin.email, "role": admin.role}, expires_delta=timedelta(hours=12))
    log_action(db, admin, "login", "admin_user", str(admin.id))
    return {"token": token, "token_type": "bearer"}
