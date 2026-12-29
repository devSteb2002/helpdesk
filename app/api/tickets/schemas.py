from pydantic import BaseModel

class createTikect(BaseModel):
    title: str
    description: str
    status: str
    user_id: int
    
