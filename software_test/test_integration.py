import pytest
import requests

BASE_URL = "http://127.0.0.1:5000"

def test_normal_order():
    response = requests.post(f"{BASE_URL}/order", json={"item": "book", "qty": 1})
    assert response.status_code == 200
    assert response.json()["剩余库存"] == 9

def test_insufficient_stock():
    response = requests.post(f"{BASE_URL}/order", json={"item": "book", "qty": 10})
    assert response.status_code == 400

def test_invalid_item():
    response = requests.post(f"{BASE_URL}/order", json={"item": "pen", "qty": 1})
    assert response.status_code == 400