from fastapi.testclient import TestClient
from app.main import app

from app.db import DATABASE_URL
print("!!! USING DATABASE_URL:", repr(DATABASE_URL))

client = TestClient(app)


def test_wallet_deposit_and_get_balance():
    wallet_id = "test-wallet-1"

    # Делаем депозит
    response = client.post(f"/api/v1/wallets/{wallet_id}/operation", json={
        "operation_type": "DEPOSIT",
        "amount": 1000
    })
    print("\n[DEPOSIT RESPONSE]", response.status_code, response.json())
    assert response.status_code == 200

    # Проверяем баланс
    response = client.get(f"/api/v1/wallets/{wallet_id}")
    print("[BALANCE RESPONSE]", response.status_code, response.json())
    assert response.status_code == 200
    data = response.json()
    assert data["balance"] == 1000


def test_wallet_withdraw_success():
    wallet_id = "test-wallet-2"

    # Делаем депозит сначала
    deposit = client.post(f"/api/v1/wallets/{wallet_id}/operation", json={
        "operation_type": "DEPOSIT",
        "amount": 500
    })
    print("\n[WITHDRAW TEST - DEPOSIT]", deposit.status_code, deposit.json())
    assert deposit.status_code == 200

    # Успешный withdraw
    response = client.post(f"/api/v1/wallets/{wallet_id}/operation", json={
        "operation_type": "WITHDRAW",
        "amount": 200
    })
    print("[WITHDRAW RESPONSE]", response.status_code, response.json())
    assert response.status_code == 200

    # Проверяем баланс
    response = client.get(f"/api/v1/wallets/{wallet_id}")
    print("[BALANCE AFTER WITHDRAW]", response.status_code, response.json())
    assert response.status_code == 200
    data = response.json()
    assert data["balance"] == 300


def test_wallet_withdraw_not_enough_money():
    wallet_id = "test-wallet-3"

    # Создаём кошелёк с 100
    deposit = client.post(f"/api/v1/wallets/{wallet_id}/operation", json={
        "operation_type": "DEPOSIT",
        "amount": 100
    })
    print("\n[NOT ENOUGH - DEPOSIT]", deposit.status_code, deposit.json())
    assert deposit.status_code == 200

    # Пытаемся снять больше, чем есть
    response = client.post(f"/api/v1/wallets/{wallet_id}/operation", json={
        "operation_type": "WITHDRAW",
        "amount": 500
    })
    print("[NOT ENOUGH - WITHDRAW RESPONSE]", response.status_code, response.json())
    assert response.status_code == 400
