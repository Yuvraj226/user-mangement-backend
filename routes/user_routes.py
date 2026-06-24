from fastapi import APIRouter,Depends,HTTPException
from database.connection import cursor
from schemas.user_schema import UpdateUserSchema

from services.rbac import admin_only



from services.user_service import (
    get_users_service,
    get_single_user_service,
    update_user_service,
    delete_user_service
)

from services.validation_service import(
      get_user_by_id_service,
      check_email_used_by_other_user_service
    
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


from fastapi import Depends, HTTPException

@router.put("/{user_id}")
def update_user(
    user_id: int,
    user: UpdateUserSchema,
    current_user=Depends(admin_only)
):

    target_user = get_user_by_id_service(
        user_id
    )

    if not target_user:

        raise HTTPException(
            status_code=404,
            detail="Target User Not Found"
        )

    if (
        user.username is None
        and user.email is None
        and user.Phone_Num is None
    ):

        raise HTTPException(
            status_code=400,
            detail="Please provide at least one field to update"
        )

    if user.email:

        existing_user = (
            check_email_used_by_other_user_service(
                user.email,
                user_id
            )
        )

        if existing_user:

            raise HTTPException(
                status_code=400,
                detail="Email Already Exists"
            )

    return update_user_service(
        performed_by=current_user["user_id"],
        user_id=user_id,
        user=user,
        target_username=target_user["username"]
    )






@router.delete("/{user_id}")
def delete_user(
    user_id: int,
    current_user=Depends(admin_only)
):

    target_user = get_user_by_id_service(
        user_id
    )

    if not target_user:

        raise HTTPException(
            status_code=404,
            detail="Target User Not Found"
        )

    return delete_user_service(
        performed_by=current_user["user_id"],
        user_id=user_id,
        target_username=target_user["username"]
    )