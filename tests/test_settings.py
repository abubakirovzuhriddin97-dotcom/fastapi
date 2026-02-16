def test_get_settings(client, auth_headers):
    response = client.get("/api/settings/", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert "default_currency" in data
    assert "reminder_time" in data

def test_update_settings(client, auth_headers):
    response = client.put(
        "/api/settings/",
        json={"default_currency": "USD", "reminder_time": 48},
        headers=auth_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["default_currency"] == "USD"
    assert data["reminder_time"] == 48