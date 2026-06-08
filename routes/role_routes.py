from fastapi import APIRouter

from schemas.role_schema import AssignRoleSchema

from services.role_service import assign_role_service

router = APIRouter(
    prefix="/assign-roles",
    tags=["Roles"]
)


@router.put("/{user_id}")
def assign_role(
    user_id: int,
    role: AssignRoleSchema
):
    performed_by = 1
      
    return assign_role_service(
        performed_by,
        user_id,
        role
    )