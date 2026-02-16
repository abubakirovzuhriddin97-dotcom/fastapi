from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class DebtBase(BaseModel):
    debt_type: str = Field(..., description="owed_to yoki owed_by")
    person_name: str = Field(..., min_length=2, max_length=100)
    amount: float = Field(..., gt=0)
    currency: str = "UZS"
    description: Optional[str] = None
    debt_date: datetime = Field(default_factory=datetime.now)
    due_date: Optional[datetime] = None
    reminder_date: Optional[datetime] = None

class DebtCreate(DebtBase):
    pass

class DebtUpdate(BaseModel):
    debt_type: Optional[str] = None
    person_name: Optional[str] = None
    amount: Optional[float] = Field(None, gt=0)
    currency: Optional[str] = None
    description: Optional[str] = None
    debt_date: Optional[datetime] = None
    due_date: Optional[datetime] = None
    reminder_date: Optional[datetime] = None
    is_paid: Optional[bool] = None

class DebtResponse(DebtBase):
    id: int
    user_id: int
    is_paid: bool
    paid_date: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True