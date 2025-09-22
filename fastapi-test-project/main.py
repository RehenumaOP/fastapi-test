from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()  # Fixed: Changed 'api' to 'app'

class Ticket(BaseModel):
    id: int
    flight_name: str
    flight_date: str  # Example: "2025-10-15"
    flight_time: str  # Example: "14:30"
    destination: str

tickets: List[Ticket] = []

@app.get("/")  # Fixed: Changed 'api' to 'app'
def index():
    return {"Message": "Welcome to the Ticket Booking System"}

@app.get("/ticket")  # Fixed: Changed 'api' to 'app'
def get_tickets():
    return tickets

@app.post("/ticket")  # Fixed: Changed 'api' to 'app'
def add_ticket(ticket: Ticket):
    tickets.append(ticket)
    return ticket

@app.put("/ticket/{ticket_id}")  # Fixed: Changed 'api' to 'app'
def update_ticket(ticket_id: int, updated_ticket: Ticket):
    for index, ticket in enumerate(tickets):
        if ticket.id == ticket_id:  # Fixed: Added missing colon
            tickets[index] = updated_ticket
            return updated_ticket
    return {"error": "Ticket Not Found"}

@app.delete("/ticket/{ticket_id}")  # Fixed: Changed 'api' to 'app'
def delete_ticket(ticket_id: int):
    for index, ticket in enumerate(tickets):
        if ticket.id == ticket_id:
            deleted_ticket = tickets.pop(index)
            return deleted_ticket
    
    return {"error": "Ticket not found, deletion failed"}