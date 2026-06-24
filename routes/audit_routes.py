from fastapi import APIRouter

from services.audit_service import (
    get_audit_logs_service
    
)

router = APIRouter(
    prefix="/audit-logs",
    tags=["Audit Logs"]
)


@router.get("/")
def get_logs():

    return get_audit_logs_service()


