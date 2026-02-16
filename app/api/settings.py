from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from ..core.database import get_db
from ..services.settings import SettingsService
from ..schemas.settings import SettingsResponse, SettingsUpdate
from ..api.deps import get_current_user
from ..models.user import User

router = APIRouter(prefix="/settings", tags=["settings"])

@router.get("/", response_model=SettingsResponse)
def get_settings(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Foydalanuvchi sozlamalarini olish"""
    settings = SettingsService.get_settings(db, current_user.id)
    return settings

@router.put("/", response_model=SettingsResponse)
def update_settings(
    settings_update: SettingsUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Sozlamalarni yangilash"""
    settings = SettingsService.update_settings(db, current_user.id, settings_update)
    return settings