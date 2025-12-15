from fastapi import Request, HTTPException
from app.core.config import get_settings

# Header tabanlı CSRF koruması (admin POST/PATCH/DELETE için).
# Token, env'deki CSRF_SECRET ile eşleşmeli.

settings = get_settings()


def csrf_protect(request: Request):
    if request.method in ("POST", "PATCH", "DELETE", "PUT"):
        token = request.headers.get("X-CSRF-Token")
        if not token:
            raise HTTPException(status_code=403, detail="csrf_missing")
        if token != settings.csrf_secret:
            raise HTTPException(status_code=403, detail="csrf_invalid")
    return True
