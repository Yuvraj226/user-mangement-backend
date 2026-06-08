from pydantic import BaseModel, EmailStr


class RegisterSchema(BaseModel):

    username: str
    email: EmailStr
    password: str
    role_id: int
    Phone_Num:int


class LoginSchema(BaseModel):

    email: EmailStr
    password: str