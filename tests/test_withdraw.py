from decimal import Decimal

async def test_withdraw_positive(client):
    # Создаём кошелёк и кладём деньги
    create_resp = await client.post("/api/v1/wallets")
    assert create_resp.status_code == 200
    wallet = create_resp.json()
    uuid = wallet["uuid"]

    await client.post(
        f"/api/v1/wallets/{uuid}/operation",
        json={"operation_type": "DEPOSIT", "amount": 200.0}
    )

    # Снимаем часть
    resp = await client.post(
        f"/api/v1/wallets/{uuid}/operation",
        json={"operation_type": "WITHDRAW", "amount": 50.0}
    )
    assert resp.status_code == 200

    data = resp.json()
    balance = Decimal(str(data["balance"]))
    assert balance == Decimal("150.00")


async def test_withdraw_insufficient_funds(client):
    create_resp = await client.post("/api/v1/wallets")
    assert create_resp.status_code == 200
    wallet = create_resp.json()
    uuid = wallet["uuid"]

    # Пытаемся снять больше, чем есть (баланс 0)
    payload = {"operation_type": "WITHDRAW", "amount": 10.0}
    resp = await client.post(f"/api/v1/wallets/{uuid}/operation", json=payload)

    assert resp.status_code == 400
    data = resp.json()
    assert "detail" in data
    assert "Insufficient funds" in data["detail"]


async def test_withdraw_nonexistent_wallet(client):
    fake_uuid = "123e4567-e89b-12d3-a456-426614174000"

    payload = {"operation_type": "WITHDRAW", "amount": 10.0}
    resp = await client.post(f"/api/v1/wallets/{fake_uuid}/operation", json=payload)

    assert resp.status_code == 404
    data = resp.json()
    assert "detail" in data
    assert "Wallet not found" in data["detail"]