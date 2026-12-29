from datetime import datetime
from pydantic import BaseModel


##EDITAR DESPUES
class login_user(BaseModel):
   user: str
   password: str
 