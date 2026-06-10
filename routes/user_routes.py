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
    current_user=Depends(admin_only)
):

    query = """
    SELECT *
    FROM users
    WHERE id = %s
    """

    cursor.execute(
        query,
        (user_id,)
    )

    target_user = cursor.fetchone()

    if not target_user:

        raise HTTPException(
            status_code=404,
            detail="Target User Not Found"
        )

    if user.email:

        email_query = """
        SELECT *
        FROM users
        WHERE email = %s
        AND id != %s
        """

        cursor.execute(
            email_query,
            (
                user.email,
                user_id
            )
        )

        existing_user = cursor.fetchone()

        if existing_user:

            raise HTTPException(
                status_code=400,
                detail="Email Already Exists"
            )

    user.username = (
        user.username
        if user.username
        else target_user["username"]
    )

    user.email = (
        user.email
        if user.email
        else target_user["email"]
    )

    user.Phone_Num = (
        user.Phone_Num
        if user.Phone_Num
        else target_user["Phone_Num"]
    )

    return update_user_service(
        performed_by=current_user["user_id"],
        user_id=user_id,
        user=user
    )




@router.delete("/{user_id}")
def delete_user(
    user_id: int,
    current_user=Depends(admin_only)
):

    query = """
    SELECT *
    FROM users
    WHERE id = %s
    """

    cursor.execute(
        query,
        (user_id,)
    )

    target_user = cursor.fetchone()

    if not target_user:

        raise HTTPException(
            status_code=404,
            detail="User Not Found"
        )

    return delete_user_service(
        performed_by=current_user["user_id"],
        user_id=user_id
    )