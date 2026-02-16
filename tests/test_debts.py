def test_create_debt(client, auth_headers):
    response = client.post(
        "/api/debts/",
        json={
            "debt_type": "owed_to",
            "person_name": "Bobur",
            "amount": 50000,
            "currency": "UZS",
            "description": "Test qarz"
        },
        headers=auth_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["person_name"] == "Bobur"
    assert data["amount"] == 50000
    assert data["debt_type"] == "owed_to"
    assert "id" in data

def test_get_debts(client, auth_headers, test_debt):
    response = client.get("/api/debts/", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 1

def test_get_debts_filter_by_type(client, auth_headers, test_debt):
    response = client.get("/api/debts/?debt_type=owed_to", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert all(d["debt_type"] == "owed_to" for d in data)

def test_get_debt_by_id(client, auth_headers, test_debt):
    response = client.get(f"/api/debts/{test_debt.id}", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == test_debt.id

def test_update_debt(client, auth_headers, test_debt):
    response = client.put(
        f"/api/debts/{test_debt.id}",
        json={"amount": 150000, "description": "Updated"},
        headers=auth_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["amount"] == 150000
    assert data["description"] == "Updated"

def test_delete_debt(client, auth_headers, test_debt):
    response = client.delete(f"/api/debts/{test_debt.id}", headers=auth_headers)
    assert response.status_code == 204

def test_mark_as_paid(client, auth_headers, test_debt):
    response = client.patch(f"/api/debts/{test_debt.id}/pay", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["is_paid"] == True