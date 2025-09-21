# test_main.py
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello World"}

def test_read_item():
    response = client.get("/items/1?q=test")
    assert response.status_code == 200
    data = response.json()
    assert data["item_id"] == 1
    assert data["query"] == "test"

def test_read_item_without_query():
    response = client.get("/items/5")
    assert response.status_code == 200
    data = response.json()
    assert data["item_id"] == 5
    assert data["query"] is None
