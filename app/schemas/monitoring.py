from pydantic import BaseModel
from typing import Dict, List
from datetime import datetime

class PersonDebt(BaseModel):
    person_name: str
    total_owed_to: float  # Menga qarzi
    total_owed_by: float  # Men qarzim
    balance: float  # Farq

class CurrencySummary(BaseModel):
    currency: str
    total_owed_to: float
    total_owed_by: float
    balance: float

class MonitoringResponse(BaseModel):
    total_owed_to: float  # Jami qarz bergan
    total_owed_by: float  # Jami qarz olgan
    balance: float  # Farq
    by_currency: List[CurrencySummary]
    by_person: List[PersonDebt]
    last_updated: datetime