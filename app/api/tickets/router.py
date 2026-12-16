from fastapi import APIRouter, Response

router = APIRouter(prefix="/tickets", tags=["tickets"])

@router.get("getTickets")
async def get_tickets():
  return []