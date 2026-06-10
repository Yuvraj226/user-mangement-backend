from fastapi import APIRouter,  HTTPException , Depends
from database.connection import cursor 
from services.validation_service import (
    check_email_exists_service,
    check_login_user_service
)
from services.password_service import (
    verify_password
)
from fastapi.security import OAuth2PasswordRequestForm
from schemas.auth_schema import (
    RegisterSchema,
    LoginSchema
)

from services.auth_service import (
    register_service,
    login_service
)

from fastapi import APIRouter, HTTPException
from services.jwt_service import (
    verify_token,
    create_access_token
)

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/register")
def register(user: RegisterSchema):
    existing_user = check_email_exists_service(
        user.email
    )

    if existing_user:

        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    return register_service(user)
    

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):

    existing_user = check_login_user_service(
    form_data.username
)
    if not existing_user:

        raise HTTPException(
            status_code=404,
            detail="Invalid Email"
        )

    if not verify_password(
        form_data.password,
        existing_user["password"]
    ):

        raise HTTPException(
            status_code=401,
            detail="Invalid Password"
        )

    return login_service(existing_user)








@router.post("/refresh")
def refresh_token(token: str):

    payload = verify_token(token)

    if not payload:
        raise HTTPException(
            status_code=401,
            detail="Invalid Refresh Token"
        )

    if payload.get("type") != "refresh":
        raise HTTPException(
            status_code=401,
            detail="Invalid Token Type"
        )

    access_token = create_access_token(
        {
            "user_id": payload["user_id"],
            "email": payload["email"],
            "role_id": payload["role_id"]
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }



