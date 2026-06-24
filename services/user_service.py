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
    user,
    target_username
):

    try:

        cursor.execute(
            "START TRANSACTION"
        )

        update_fields = []
        values = []

        if user.username is not None:

            update_fields.append(
                "username = %s"
            )

            values.append(
                user.username
            )

        if user.email is not None:

            update_fields.append(
                "email = %s"
            )

            values.append(
                user.email
            )

        if user.Phone_Num is not None:

            update_fields.append(
                "Phone_Num = %s"
            )

            values.append(
                user.Phone_Num
            )

        query = f"""
        UPDATE users
        SET {', '.join(update_fields)}
        WHERE id = %s
        """

        values.append(user_id)

        cursor.execute(
            query,
            tuple(values)
        )

        create_audit_log_service(
            performed_by=performed_by,
            target_user_id=user_id,
            action="UPDATE_USER",
            description=f"User updated {target_username}"
        )

        cursor.execute(
            "COMMIT"
        )

        return {
            "message": "User Updated Successfully"
        }

    except Exception:

        cursor.execute(
            "ROLLBACK"
        )

        raise HTTPException(
            status_code=500,
            detail="Something went wrong. Please try again later."
        )
      
      
        
    
  

def delete_user_service(
    performed_by,
    user_id,
    target_username
):

    try:

        cursor.execute(
            "START TRANSACTION"
        )

        create_audit_log_service(
            performed_by=performed_by,
            target_user_id=user_id,
            action="DELETE_USER",
            description=f"User deleted {target_username}"
        )

        query = """
        DELETE FROM users
        WHERE id = %s
        """

        cursor.execute(
            query,
            (user_id,)
        )

        cursor.execute(
            "COMMIT"
        )

        return {
            "message": "User Deleted Successfully"
        }

    except Exception:

        cursor.execute(
            "ROLLBACK"
        )

        raise HTTPException(
            status_code=500,
            detail="Something went wrong. Please try again later."
        )