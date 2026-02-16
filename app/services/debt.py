from sqlalchemy.orm import Session
from sqlalchemy import and_
from typing import Optional, List
from datetime import datetime
from ..models.debt import Debt
from ..schemas.debt import DebtCreate, DebtUpdate

class DebtService:
    @staticmethod
    def create_debt(db: Session, debt_data: DebtCreate, user_id: int) -> Debt:
        debt = Debt(**debt_data.model_dump(), user_id=user_id)
        db.add(debt)
        db.commit()
        db.refresh(debt)
        return debt
    
    @staticmethod
    def get_debts(
        db: Session, 
        user_id: int, 
        debt_type: Optional[str] = None,
        person_name: Optional[str] = None,
        skip: int = 0, 
        limit: int = 100
    ) -> List[Debt]:
        query = db.query(Debt).filter(Debt.user_id == user_id)
        
        if debt_type:
            query = query.filter(Debt.debt_type == debt_type)
        
        if person_name:
            query = query.filter(Debt.person_name.ilike(f"%{person_name}%"))
        
        return query.offset(skip).limit(limit).all()
    
    @staticmethod
    def get_debt(db: Session, debt_id: int, user_id: int) -> Optional[Debt]:
        return db.query(Debt).filter(
            and_(Debt.id == debt_id, Debt.user_id == user_id)
        ).first()
    
    @staticmethod
    def update_debt(db: Session, debt: Debt, debt_update: DebtUpdate) -> Debt:
        update_data = debt_update.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(debt, key, value)
        
        debt.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(debt)
        return debt
    
    @staticmethod
    def delete_debt(db: Session, debt: Debt) -> None:
        db.delete(debt)
        db.commit()
    
    @staticmethod
    def mark_as_paid(db: Session, debt: Debt) -> Debt:
        debt.is_paid = True
        debt.paid_date = datetime.utcnow()
        debt.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(debt)
        return debt