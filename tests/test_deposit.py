from decimal import Decimal

async def test_deposit_positive(client):
    # Создаём кошелёк
    create_resp = await client.post("/api/v1/wallets")
    assert create_resp.status_code == 200
    wallet = create_resp.json()
    uuid = wallet["uuid"]

    # Делаем пополнение
    payload = {"operation_type": "DEPOSIT", "amount": 100.50}
    resp = await client.post(f"/api/v1/wallets/{uuid}/operation", json=payload)
    assert resp.status_code == 200

    data = resp.json()
    # Сравниваем через Decimal — надёжно при любом формате JSON
    balance = Decimal(str(data["balance"]))
    assert balance == Decimal("100.50")


async def test_deposit_with_zero_amount(client):
    create_resp = await client.post("/api/v1/wallets")
    assert create_resp.status_code == 200
    wallet = create_resp.json()
    uuid = wallet["uuid"]

    payload = {"operation_type": "DEPOSIT", "amount": 0}
    resp = await client.post(f"/api/v1/wallets/{uuid}/operation", json=payload)
    assert resp.status_code == 200

    data = resp.json()
    balance = Decimal(str(data["balance"]))
    assert balance == Decimal("0.00")

    
async def test_deposit_invalid_operation_type(client):
    create_resp = await client.post("/api/v1/wallets")
    assert create_resp.status_code == 200
    wallet = create_resp.json()
    uuid = wallet["uuid"]

    payload = {"operation_type": "INVALID_TYPE", "amount": 50.0}
    resp = await client.post(f"/api/v1/wallets/{uuid}/operation", json=payload)

    assert resp.status_code == 400
    data = resp.json()
    assert "detail" in data
    assert "Invalid operation type" in data["detail"]