from fastapi import APIRouter, Response
from sqlalchemy.orm import Session

from app.api.user.schemas import login_user
from app.api.tickets.schemas import createTikect

router = APIRouter(prefix="/user", tags=["users"])

@router.get("/")
async def get_users():
  return []

@router.post("/")
async def login(login: login_user, response: Response):
  response.status_code= 200
  return {
    "msg": "credenciales correctas"
  }
  

@router.post("/tickets")
async def createTikect(ticket: createTikect, response: Response):

  try:
    pass
  finally:
    pass

  pass
