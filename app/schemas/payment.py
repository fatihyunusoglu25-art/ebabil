from pydantic import BaseModel


class PaymentInitRequest(BaseModel):
    order_id: str
    idempotency_key: str


class PaymentInitResponse(BaseModel):
    payment_id: str
    checkout_form_content: str
    redirect_url: str


class PaymentWebhookResponse(BaseModel):
    ok: bool = True
