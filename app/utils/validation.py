import re
from fastapi import HTTPException


PHONE_REGEX = re.compile(r"^[0-9+()\\-\\s]{7,20}$")


def validate_phone(phone: str):
    if not PHONE_REGEX.match(phone):
        raise HTTPException(status_code=400, detail="invalid_phone")


def validate_length(value: str, field: str, min_len: int, max_len: int):
    if value is None:
        raise HTTPException(status_code=400, detail=f"{field}_required")
    if not (min_len <= len(value) <= max_len):
        raise HTTPException(status_code=400, detail=f"{field}_length_invalid")


def ensure_positive(number, field: str):
    try:
        val = float(number)
    except Exception:
        raise HTTPException(status_code=400, detail=f"{field}_invalid")
    if val <= 0:
        raise HTTPException(status_code=400, detail=f"{field}_must_be_positive")
    return val


def validate_email(email: str):
    if not email or "@" not in email:
        raise HTTPException(status_code=400, detail="email_invalid")
