from fastapi import FastAPI

#routes
from app.api.user.router import router as user_router
from app.api.tickets.router import router as tickets_router

app = FastAPI()
app.include_router(user_router)
app.include_router(tickets_router)

@app.get("/")
async def root():
    return {"message": "hello world"}