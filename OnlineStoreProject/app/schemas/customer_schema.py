from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict, field_validator
import re

class CustomerCreate(BaseModel):
    full_name: str = Field(min_length=1, max_length=180)
    email: str = Field(min_length=5, max_length=255)
    contact_number: str | None = Field(default=None, max_length=40)
    delivery_address: str = Field(min_length=1)

    @field_validator("email")
    @classmethod
    def valid_email(cls, value):
        value = value.strip().lower()
        if not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", value):
            raise ValueError("A valid email address is required")
        return value

class CustomerUpdate(CustomerCreate):
    pass

class CustomerOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    full_name: str
    email: str
    contact_number: str | None
    delivery_address: str
    created_at: datetime
