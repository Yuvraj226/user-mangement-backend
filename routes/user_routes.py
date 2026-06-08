from fastapi import APIRouter,HTTPException,Depends,Header
from database.connection import cursor
from schemas.user_schema import UpdateUserSchema



from services.user_service import (
    get_users_service,
    get_single_user_service,
    update_user_service,
    delete_user_service
)
from services.auth_dependency import (
    get_current_user
)


router = APIRouter(
    prefix="/users",
    tags=["Users"]
)



@router.get("/")
def get_users(
    current_user = Depends(get_current_user)
):

    return get_users_service()


@router.get("/{user_id}")
def get_single_user(
    user_id: int,
    current_user = Depends(get_current_user)
):

    return get_single_user_service(user_id)


@router.put("/{user_id}")
def update_user(
    user_id: int,
    user: UpdateUserSchema,
    current_user = Depends(get_current_user)
):

    return update_user_service(
        performed_by=current_user["user_id"],
        user_id=user_id,
        user=user
    )


@router.delete("/{user_id}")
def delete_user(
    user_id: int,
    current_user = Depends(get_current_user)
):

    return delete_user_service(user_id)