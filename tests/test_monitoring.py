from app.models.debt import DebtType

def test_get_monitoring(client, auth_headers, db_session, test_user):
    # Create some test debts
    debts = [
        {
            "user_id": test_user.id,
            "debt_type": DebtType.OWED_TO,
            "person_name": "Ali",
            "amount": 100000,
            "currency": "UZS"
        },
        {
            "user_id": test_user.id,
            "debt_type": DebtType.OWED_TO,
            "person_name": "Vali",
            "amount": 200000,
            "currency": "UZS"
        },
        {
            "user_id": test_user.id,
            "debt_type": DebtType.OWED_BY,
            "person_name": "Bobur",
            "amount": 50000,
            "currency": "UZS"
        }
    ]
    
    for debt_data in debts:
        from app.models.debt import Debt
        debt = Debt(**debt_data)
        db_session.add(debt)
    db_session.commit()
    
    response = client.get("/api/monitoring/", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    
    assert data["total_owed_to"] == 300000
    assert data["total_owed_by"] == 50000
    assert data["balance"] == 250000
    assert len(data["by_currency"]) > 0
    assert len(data["by_person"]) > 0