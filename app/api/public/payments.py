from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services import payment_service
from app.schemas import PaymentInitRequest, PaymentInitResponse, PaymentWebhookResponse
from app.core.rate_limit import rate_limiter
from app.core.config import get_settings

settings = get_settings()

router = APIRouter(prefix="/payments/iyzico")


@router.post("/init", summary="iyzico ödeme başlat", response_model=PaymentInitResponse, dependencies=[Depends(rate_limiter(limit=5, window_seconds=60, scope="payments_init"))])
def init_payment(payload: PaymentInitRequest, db: Session = Depends(get_db)):
    result = payment_service.init_payment(db, payload.order_id, payload.idempotency_key)
    payment = result["payment"]
    return PaymentInitResponse(
        payment_id=str(payment.id),
        checkout_form_content=result["checkout_form_content"],
        redirect_url=result["redirect_url"],
    )


@router.post("/webhook", summary="iyzico webhook", response_model=PaymentWebhookResponse, dependencies=[Depends(rate_limiter(limit=30, window_seconds=60, scope="payments_webhook"))])
async def iyzico_webhook(request: Request, db: Session = Depends(get_db)):
    # IP allowlist kontrolü (varsa)
    if settings.webhook_allowed_ips:
        client_ip = request.client.host if request.client else None
        if client_ip not in settings.webhook_allowed_ips:
            raise HTTPException(status_code=403, detail="ip_not_allowed")
    body = await request.json()
    if not body:
        raise HTTPException(status_code=400, detail="invalid_signature")
    payment_service.handle_webhook(db, body)
    return PaymentWebhookResponse(ok=True)
