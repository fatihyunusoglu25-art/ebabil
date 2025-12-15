from fastapi import FastAPI
from app.api.public import public_router
from app.api.admin import admin_router
from app.core.database import SessionLocal, engine
from app.core.auth import seed_admin_user
from sqlalchemy import text


def create_app() -> FastAPI:
    app = FastAPI(
        title="Ebabil API",
        version="0.1.0",
        description="Ebabil premium el yapımı deri atölyesi için FastAPI backend",
    )

    # Public ve admin router'larını mount et
    app.include_router(public_router, prefix="/api")
    app.include_router(admin_router, prefix="/api/admin")
    return app


app = create_app()


@app.on_event("startup")
def startup_seed_admin():
    db = SessionLocal()
    try:
        seed_admin_user(db)
    finally:
        db.close()


@app.get("/healthz", tags=["health"])
def healthz():
    # Basit DB ping ile health kontrol
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return {"status": "ok", "db": "up"}
    except Exception:
        return {"status": "degraded", "db": "down"}
