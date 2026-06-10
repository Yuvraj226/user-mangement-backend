from database.connection import conn, cursor
from services.audit_service import create_audit_log_service
from fastapi import HTTPException

def get_users_service():

    query = "SELECT * FROM users"

    cursor.execute(query)

    return cursor.fetchall()


def get_single_user_service(user_id):

    query = """
    SELECT * FROM users
    WHERE id = %s
    """

    cursor.execute(query, (user_id,))

    return cursor.fetchone()


def update_user_service(
    performed_by,
    user_id,
    user
):

    try:

        cursor.execute(
            "START TRANSACTION"
        )

        update_query = """
        UPDATE users
        SET
            username = %s,
            email = %s,
            Phone_Num = %s
        WHERE id = %s
        """

        values = (
            user.username,
            user.email,
            user.Phone_Num,
            user_id
        )

        cursor.execute(
            update_query,
            values
        )

        create_audit_log_service(
            performed_by=performed_by,
            target_user_id=user_id,
            action="UPDATE_USER",
            description=f"User_ID {performed_by} updated User_ID {user_id}"
        )

        cursor.execute(
            "COMMIT"
        )

        return {
            "message": "User Updated Successfully"
        }

    except Exception as error:

        cursor.execute(
            "ROLLBACK"
        )

        return {
            "error": str(error)
        }
    
      
      
        
    
  

def delete_user_service(
    performed_by,
    user_id
):

    try:

        cursor.execute(
            "START TRANSACTION"
        )

        query = """
        DELETE FROM users
        WHERE id = %s
        """

        cursor.execute(
            query,
            (user_id,)
        )

        create_audit_log_service(
            performed_by=performed_by,
            target_user_id=user_id,
            action="DELETE_USER",
            description=f"User_ID {performed_by} deleted User_ID {user_id}"
        )

        cursor.execute(
            "COMMIT"
        )

        return {
            "message": "User deleted successfully"
        }

    except Exception as error:

        cursor.execute(
            "ROLLBACK"
        )

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
     