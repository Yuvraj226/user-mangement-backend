from typing import Optional
from pydantic import BaseModel

class UpdateUserSchema(BaseModel):
    username: Optional[str] = None
    email: Optional[str] = None
    Phone_Num: Optional[str] = None