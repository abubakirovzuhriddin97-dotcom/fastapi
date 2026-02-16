from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from ..core.database import Base

class Debt(Base):
    __tablename__ = "debts"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    debt_type = Column(String, nullable=False)  # "owed_to" yoki "owed_by"
    person_name = Column(String, nullable=False)
    amount = Column(Float, nullable=False)
    currency = Column(String, default="UZS")
    description = Column(String, nullable=True)
    debt_date = Column(DateTime, default=datetime.utcnow)
    due_date = Column(DateTime, nullable=True)
    reminder_date = Column(DateTime, nullable=True)
    is_paid = Column(Boolean, default=False)
    paid_date = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="debts")

# Export qilinayotgan class'lar
__all__ = ["Debt"]