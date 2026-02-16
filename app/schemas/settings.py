from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class SettingsBase(BaseModel):
    default_currency: str = "UZS"
    reminder_time: int = 24

class SettingsCreate(SettingsBase):
    pass

class SettingsUpdate(SettingsBase):
    default_currency: Optional[str] = None
    reminder_time: Optional[int] = None

class SettingsResponse(SettingsBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True