from sqlalchemy.orm import Session
from ..models.settings import UserSettings
from ..schemas.settings import SettingsCreate, SettingsUpdate

class SettingsService:
    @staticmethod
    def get_settings(db: Session, user_id: int) -> UserSettings:
        settings = db.query(UserSettings).filter(UserSettings.user_id == user_id).first()
        if not settings:
            settings = UserSettings(user_id=user_id)
            db.add(settings)
            db.commit()
            db.refresh(settings)
        return settings
    
    @staticmethod
    def update_settings(db: Session, user_id: int, settings_update: SettingsUpdate) -> UserSettings:
        settings = SettingsService.get_settings(db, user_id)
        
        for key, value in settings_update.model_dump(exclude_unset=True).items():
            setattr(settings, key, value)
        
        db.commit()
        db.refresh(settings)
        return settings