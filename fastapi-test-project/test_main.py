# test_main.py
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_index():
    """Test the root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"Message": "Welcome to the Ticket Booking System"}

def test_get_empty_tickets():
    """Test getting tickets when list is empty"""
    response = client.get("/ticket")
    assert response.status_code == 200
    assert response.json() == []

def test_add_ticket():
    """Test adding a new ticket"""
    ticket_data = {
        "id": 1,
        "flight_name": "AI101",
        "flight_date": "2025-10-15",
        "flight_time": "14:30",
        "destination": "Delhi"
    }
    response = client.post("/ticket", json=ticket_data)
    assert response.status_code == 200
    assert response.json() == ticket_data

def test_get_tickets_after_adding():
    """Test getting tickets after adding one"""
    response = client.get("/ticket")
    assert response.status_code == 200
    tickets = response.json()
    assert len(tickets) >= 1
    assert tickets[0]["id"] == 1
    assert tickets[0]["flight_name"] == "AI101"

def test_update_ticket():
    """Test updating an existing ticket"""
    updated_data = {
        "id": 1,
        "flight_name": "AI102",
        "flight_date": "2025-10-16",
        "flight_time": "15:30",
        "destination": "Mumbai"
    }
    response = client.put("/ticket/1", json=updated_data)
    assert response.status_code == 200
    assert response.json() == updated_data

def test_update_nonexistent_ticket():
    """Test updating a ticket that doesn't exist"""
    ticket_data = {
        "id": 999,
        "flight_name": "AI999",
        "flight_date": "2025-12-25",
        "flight_time": "10:00",
        "destination": "Kolkata"
    }
    response = client.put("/ticket/999", json=ticket_data)
    assert response.status_code == 200
    assert response.json() == {"error": "Ticket Not Found"}

def test_delete_ticket():
    """Test deleting an existing ticket"""
    response = client.delete("/ticket/1")
    assert response.status_code == 200
    deleted_ticket = response.json()
    assert deleted_ticket["id"] == 1

def test_delete_nonexistent_ticket():
    """Test deleting a ticket that doesn't exist"""
    response = client.delete("/ticket/999")
    assert response.status_code == 200
    assert response.json() == {"error": "Ticket not found, deletion failed"}