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
        
        admin_query = """
        SELECT id, username
        FROM users
        WHERE id = %s
        """

        cursor.execute(
            admin_query,
            (performed_by,)
        )

        admin = cursor.fetchone()
        
        if not admin:
            raise HTTPException(
                status_code = 404,
                detail = "performed by user not found"
            )

        target_query = """
        SELECT id, username
        FROM users
        WHERE id = %s
        """

        cursor.execute(
            target_query,
            (user_id,)
        )

        target_user = cursor.fetchone()
        
        if not target_user:
         raise HTTPException(
        status_code=404,
        detail="Target User Not Found"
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
            description=f"User {admin['username']} (User_ID: {admin['id']}) updated user {target_user['username']} (User_ID: {target_user['id']})"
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

def delete_user_service(user_id):
   
    query = '''
    DELETE FROM users 
    WHERE id = %s
    '''
    
    cursor.execute(query,(user_id,))
    conn.commit()
    
    return{
        "message":"USer deleted successfully"
    }
     