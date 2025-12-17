from pydantic import BaseModel, EmailStr
from uuid import UUID
from datetime import datetime
from typing import Optional


class UserResponseSchema(BaseModel):
    id: Optional[int] = None
    uuid: Optional[UUID] = None
    full_name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone_number: Optional[str] = None
    is_active:  Optional[bool] = None
    is_verified:  Optional[bool] = None
    created_at:  Optional[datetime] = None
    updated_at: Optional[datetime] = None


    class Config:
        from_attributes = True  

