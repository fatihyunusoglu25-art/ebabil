import datetime
import uuid


def generate_order_number() -> str:
    # Basit, benzersiz ve sıralı format: EBA-YYYYMMDD-<short>
    today = datetime.datetime.utcnow().strftime("%Y%m%d")
    short = uuid.uuid4().hex[:6].upper()
    return f"EBA-{today}-{short}"
