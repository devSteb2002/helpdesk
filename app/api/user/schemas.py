from datetime import datetime
from pydantic import BaseModel

class login_user(BaseModel):
   user: str
   password: str

