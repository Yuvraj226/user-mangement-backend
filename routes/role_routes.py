from fastapi import APIRouter

from schemas.role_schema import AssignRoleSchema

from services.role_service import assign_role_service

from services.rbac import admin_only



from fastapi import Depends

router = APIRouter(
    prefix="/assign-roles",
    tags=["Roles"]
)




@router.put("/{user_id}")
def assign_role(
    user_id: int,
    role: AssignRoleSchema,
    current_user=Depends(admin_only)
):

    return assign_role_service(
        performed_by=current_user["user_id"],
        user_id=user_id,
        role=role
    )