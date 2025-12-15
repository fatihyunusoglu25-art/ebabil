from sqlalchemy.orm import Session
from app.models import AuditLog, AdminUser
from typing import Optional


def log_action(db: Session, actor: Optional[AdminUser], action: str, entity: str, entity_id: str, meta: dict | None = None):
    entry = AuditLog(
        actor=actor,
        action=action,
        entity=entity,
        entity_id=entity_id,
        meta=meta or {},
    )
    db.add(entry)
    db.commit()
    return entry
