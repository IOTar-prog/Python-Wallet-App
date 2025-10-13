from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)
test_uuid = None


def test_wallet_creation():
    response = client.post("/api/v1/wallets/create_wallet/", headers={"Content-Type": "application/json"}, json={})
    print("\n[CREATE WALLET RESPONSE]", response.status_code, response.json())
    assert response.status_code == 200
    data = response.json()
    global test_uuid
    test_uuid = data["uuid"]



def test_wallet_deposit_and_get_balance():
    wallet_uuid = test_uuid

    response = client.patch(f"/api/v1/wallets/deposit/{wallet_uuid}?amount=1000")
    print("\n[DEPOSIT RESPONSE]", response.status_code, response.json())
    assert response.status_code == 200

    response = client.get(f"/api/v1/wallets/{wallet_uuid}")
    assert response.status_code == 200
    data = response.json()
    assert data["balance"] == 1000


def test_wallet_withdraw_success():
    wallet_uuid = test_uuid

    response = client.patch(f"/api/v1/wallets/withdraw/{wallet_uuid}?amount=1000")
    print("\n[WITHDRAW RESPONSE]", response.status_code, response.json())
    assert response.status_code == 200

    response = client.get(f"/api/v1/wallets/{wallet_uuid}")
    assert response.status_code == 200
    data = response.json()
    assert data["balance"] == 0


def test_wallet_withdraw_not_enough_money():
    wallet_uuid = test_uuid

    response = client.patch(f"/api/v1/wallets/withdraw/{wallet_uuid}?amount=1000")
    print("\n[WITHDRAW  INSUFFICIENT FUNDS RESPONSE]", response.status_code, response.json())
    assert response.status_code == 400


def test_wallet_deleting():
    wallet_uuid = test_uuid

    response = client.delete(f"/api/v1/wallets/delete/{wallet_uuid}")
    print("\n[DELETE RESPONSE]", response.status_code)
    assert response.status_code == 204
