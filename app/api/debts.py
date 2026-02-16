from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime

from ..core.database import get_db
from ..services.debt import DebtService
from ..schemas.debt import DebtCreate, DebtUpdate, DebtResponse
from ..api.deps import get_current_user
from ..models.user import User

router = APIRouter(prefix="/debts", tags=["debts"])

@router.post("/", response_model=DebtResponse)
def create_debt(
    debt_data: DebtCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Yangi qarz qo'shish"""
    return DebtService.create_debt(db, debt_data, current_user.id)

@router.get("/", response_model=List[DebtResponse])
def get_debts(
    debt_type: Optional[str] = Query(None, description="Qarz turi (owed_to yoki owed_by)"),
    person_name: Optional[str] = Query(None, description="Shaxs nomi"),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Qarzlar ro'yxatini olish"""
    return DebtService.get_debts(db, current_user.id, debt_type, person_name, skip, limit)

@router.get("/{debt_id}", response_model=DebtResponse)
def get_debt(
    debt_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Bitta qarzni olish"""
    debt = DebtService.get_debt(db, debt_id, current_user.id)
    if not debt:
        raise HTTPException(status_code=404, detail="Qarz topilmadi")
    return debt

@router.put("/{debt_id}", response_model=DebtResponse)
def update_debt(
    debt_id: int,
    debt_update: DebtUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Qarzni yangilash"""
    debt = DebtService.get_debt(db, debt_id, current_user.id)
    if not debt:
        raise HTTPException(status_code=404, detail="Qarz topilmadi")
    return DebtService.update_debt(db, debt, debt_update)

@router.delete("/{debt_id}", status_code=204)
def delete_debt(
    debt_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Qarzni o'chirish"""
    debt = DebtService.get_debt(db, debt_id, current_user.id)
    if not debt:
        raise HTTPException(status_code=404, detail="Qarz topilmadi")
    DebtService.delete_debt(db, debt)

@router.patch("/{debt_id}/pay", response_model=DebtResponse)
def mark_as_paid(
    debt_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Qarzni to'langan deb belgilash"""
    debt = DebtService.get_debt(db, debt_id, current_user.id)
    if not debt:
        raise HTTPException(status_code=404, detail="Qarz topilmadi")
    return DebtService.mark_as_paid(db, debt)