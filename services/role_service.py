from database.connection import conn,cursor
from services.audit_service import (
    create_audit_log_service
)

def assign_role_service(performed_by,user_id, role):
    query = '''
    UPDATE users
    SET role_id = %s
    WHERE id = %s
    '''
    
    values = (
        role.role_id,
        user_id
    )
    
    cursor.execute(query, values)
    
    conn.commit()
    create_audit_log_service(
        performed_by=performed_by,
        target_user_id=user_id,
        action="ASSIGN_ROLE",
        description=f"User {performed_by} changed role of user {user_id}"
    )

    return {
        "message":"Role Assigned Successfully"
    }
    