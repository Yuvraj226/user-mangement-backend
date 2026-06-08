from fastapi import APIRouter

from services.audit_service import (
    get_audit_logs_service,
    get_logs_by_user_service,
    get_logs_by_action_service
)

router = APIRouter(
    prefix="/audit-logs",
    tags=["Audit Logs"]
)


@router.get("/")
def get_logs():

    return get_audit_logs_service()


@router.get("/user/{user_id}")
def get_logs_by_user(user_id: int):

    return get_logs_by_user_service(user_id)


@router.get("/action/{action}")
def get_logs_by_action(action: str):

    return get_logs_by_action_service(action)