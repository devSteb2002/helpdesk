from fastapi import FastAPI

#routes
from app.api.user.router import router as user_router

app = FastAPI()
app.include_router(user_router)

@app.get("/")
async def root():
    return {"message": "hello world"}