from fastapi import APIRouter, HTTPException, status
from app.db.session import get_db
from sqlalchemy.orm import Session
from app.api.tickets.schemas import createTikect


router = APIRouter(prefix="/tickets", tags=["tickets"])

@router.get("/getTickets")
async def get_tickets():
  return []

@router.post("/addTicket", response_model=createTikect, status_code=status.HTTP_201_CREATED)
async def created_ticket(ticket: createTikect, db: Session ):
  try:

    return {}
  except Exception:
    raise HTTPException(
      status_code = status.HTTP_500_INTERNAL_SERVER_ERROR,
      detail = "could not create ticket"
    )