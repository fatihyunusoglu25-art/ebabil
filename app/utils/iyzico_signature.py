import hmac
import hashlib
import base64
from app.core.config import get_settings


def verify_signature(payload: dict, signature: str) -> bool:
    """
    Basit HMAC doğrulama placeholder'ı. Gerçek iyzico imza kuralları belgelere göre uyarlanmalı.
    """
    settings = get_settings()
    body_bytes = str(payload).encode("utf-8")
    computed = base64.b64encode(
        hmac.new(settings.iyzico_api_secret.encode("utf-8"), body_bytes, hashlib.sha256).digest()
    ).decode("utf-8")
    return hmac.compare_digest(computed, signature)
