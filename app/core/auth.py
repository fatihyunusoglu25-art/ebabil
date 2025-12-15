from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import decode_access_token, verify_password, create_access_token, get_password_hash
from app.core.config import get_settings
from app.models import AdminUser

settings = get_settings()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/admin/login")


def authenticate_admin(db: Session, email: str, password: str):
    admin = db.query(AdminUser).filter(AdminUser.email == email).first()
    if not admin:
        return None
    if not verify_password(password, admin.password_hash):
        return None
    return admin


def get_current_admin(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="invalid_credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = decode_access_token(token)
        email: str = payload.get("sub")
        role: str = payload.get("role")
        if email is None or role != "admin":
            raise credentials_exception
    except Exception:
        raise credentials_exception

    admin = db.query(AdminUser).filter(AdminUser.email == email).first()
    if admin is None:
        raise credentials_exception
    return admin


def seed_admin_user(db: Session):
    if db.query(AdminUser).count() > 0:
        return
    if not settings.admin_seed_email or not settings.admin_seed_password:
        return
    admin = AdminUser(
        email=settings.admin_seed_email,
        password_hash=get_password_hash(settings.admin_seed_password),
        role="admin",
    )
    db.add(admin)
    db.commit()
