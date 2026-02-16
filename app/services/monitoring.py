from sqlalchemy.orm import Session
from typing import List
from datetime import datetime
from ..models.debt import Debt
from ..schemas.monitoring import MonitoringResponse, CurrencySummary, PersonDebt

class MonitoringService:
    @staticmethod
    def get_statistics(db: Session, user_id: int) -> MonitoringResponse:
        # Barcha qarzlarni olish
        debts = db.query(Debt).filter(Debt.user_id == user_id).all()
        
        # Umumiy hisob
        total_owed_to = sum(d.amount for d in debts if d.debt_type == "owed_to" and not d.is_paid)
        total_owed_by = sum(d.amount for d in debts if d.debt_type == "owed_by" and not d.is_paid)
        balance = total_owed_to - total_owed_by
        
        # Valyutalar bo'yicha
        currency_stats = {}
        for debt in debts:
            if debt.is_paid:
                continue
            if debt.currency not in currency_stats:
                currency_stats[debt.currency] = {"owed_to": 0, "owed_by": 0}
            
            if debt.debt_type == "owed_to":
                currency_stats[debt.currency]["owed_to"] += debt.amount
            else:
                currency_stats[debt.currency]["owed_by"] += debt.amount
        
        by_currency = [
            CurrencySummary(
                currency=curr,
                total_owed_to=stats["owed_to"],
                total_owed_by=stats["owed_by"],
                balance=stats["owed_to"] - stats["owed_by"]
            )
            for curr, stats in currency_stats.items()
        ]
        
        # Odamlar bo'yicha
        person_stats = {}
        for debt in debts:
            if debt.is_paid:
                continue
            if debt.person_name not in person_stats:
                person_stats[debt.person_name] = {"owed_to": 0, "owed_by": 0}
            
            if debt.debt_type == "owed_to":
                person_stats[debt.person_name]["owed_to"] += debt.amount
            else:
                person_stats[debt.person_name]["owed_by"] += debt.amount
        
        by_person = [
            PersonDebt(
                person_name=name,
                total_owed_to=stats["owed_to"],
                total_owed_by=stats["owed_by"],
                balance=stats["owed_to"] - stats["owed_by"]
            )
            for name, stats in person_stats.items()
        ]
        
        return MonitoringResponse(
            total_owed_to=total_owed_to,
            total_owed_by=total_owed_by,
            balance=balance,
            by_currency=by_currency,
            by_person=by_person,
            last_updated=datetime.utcnow()
        )