from pydantic import BaseModel, EmailStr

class UpdateUserSchema(BaseModel):

    username: str
    email: EmailStr
    Phone_Num:int