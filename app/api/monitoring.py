from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..core.database import get_db
from ..services.monitoring import MonitoringService
from ..schemas.monitoring import MonitoringResponse
from ..api.deps import get_current_user
from ..models.user import User

router = APIRouter(prefix="/monitoring", tags=["monitoring"])

@router.get("/", response_model=MonitoringResponse)
def get_statistics(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Umumiy statistika va monitoring ma'lumotlarini olish"""
    stats = MonitoringService.get_statistics(db, current_user.id)
    return stats