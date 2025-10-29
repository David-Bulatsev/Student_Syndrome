from pydantic import BaseModel
from datetime import datetime
from typing import Optional
import uuid


class UserBase(BaseModel):
    telegram_id: int
    username: Optional[str] = None
    region_code: str
    notify_enabled: bool = True
    notify_discount_threshold: int = 10


class UserCreate(UserBase):
    pass


class UserUpdate(BaseModel):
    username: Optional[str] = None
    region_code: Optional[str] = None
    notify_enabled: Optional[bool] = None
    notify_discount_threshold: Optional[int] = None


class User(UserBase):
    id: uuid.UUID
    created_at: datetime

    class Config:
        from_attributes = True


class WishlistItemBase(BaseModel):
    user_id: uuid.UUID
    canonical_product_id: uuid.UUID


class WishlistItemCreate(WishlistItemBase):
    pass


class WishlistItem(WishlistItemBase):
    id: uuid.UUID
    created_at: datetime

    class Config:
        from_attributes = True