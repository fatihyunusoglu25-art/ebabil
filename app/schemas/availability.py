from pydantic import BaseModel
from typing import Optional


class AvailabilityPeriod(BaseModel):
    id: str
    starts_at: str
    ends_at: str

    class Config:
        orm_mode = True


class AvailabilityStatus(BaseModel):
    is_open: bool
    message: str
    period: Optional[AvailabilityPeriod] = None
