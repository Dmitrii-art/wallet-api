from decimal import Decimal
import httpx

async def test_create_wallet_positive(client: httpx.AsyncClient):
    resp = await client.post("/api/v1/wallets")
    assert resp.status_code == 200

    data = resp.json()
    assert "uuid" in data
    assert "balance" in data

    # Приводим к Decimal: работает и для строки "0.00", и для числа 0.0
    balance = Decimal(str(data["balance"]))
    assert balance == Decimal("0.00")


async def test_create_wallet_returns_correct_structure(client: httpx.AsyncClient):
    resp = await client.post("/api/v1/wallets")
    assert resp.status_code == 200
    data = resp.json()

    assert isinstance(data["uuid"], str)
    assert len(data["uuid"]) > 0
    Decimal(str(data["balance"])) 

async def test_create_wallet_only_accepts_post(client: httpx.AsyncClient):
    resp = await client.get("/api/v1/wallets")  # GET вместо POST
    # FastAPI вернёт 405 Method Not Allowed — это тоже корректная обработка
    assert resp.status_code in (405, 404)