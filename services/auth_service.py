from database.connection import conn, cursor
from fastapi import HTTPException
from services.audit_service import (
    create_audit_log_service
)
from services.password_service import (
    hash_password
)
from services.jwt_service import (
    create_access_token,
    create_refresh_token
)


def register_service(user):

    try:

        cursor.execute(
            "START TRANSACTION"
        )
        
        insert_query = """
        INSERT INTO users
        (
            username,
            email,
            password,
            role_id,
            Phone_Num
        )
        VALUES (%s, %s, %s, %s,%s)
        """
        
        hashed_password = hash_password(
        user.password
        )

        values = (
            user.username,
            user.email,
            hashed_password,
            user.role_id,
            user.Phone_Num
        )

        cursor.execute(
            insert_query,
            values
        )

        
        new_user_id = cursor.lastrowid

        
        create_audit_log_service(
            performed_by=new_user_id,
            target_user_id=new_user_id,
            action="REGISTER",
            description=f"User {user.username} registered"
        )
        
        

        
        cursor.execute(
            "COMMIT"
        )

        return {
            "message": "User Registered Successfully"
        }

    except Exception as error:

        cursor.execute(
            "ROLLBACK"
        )

        return {
            "error": str(error)
        }



def login_service(existing_user):

    try:

        cursor.execute(
            "START TRANSACTION"
        )

        create_audit_log_service(
            performed_by=existing_user["id"],
            target_user_id=existing_user["id"],
            action="LOGIN",
            description=f"User {existing_user['username']} logged in"
        )
        
        payload = {
         "user_id": existing_user["id"],
         "username": existing_user["username"],
         "email": existing_user["email"],
         "role_id": existing_user["role_id"]
         }
        
        access_token = create_access_token(payload)
        
        refresh_token = create_refresh_token(payload)



        cursor.execute(
            "COMMIT"
        )

        return {
            "message": "Login Successful",
            "access_token": access_token,
            "refresh_token":refresh_token,
            "token_type": "bearer"
        }
        
    except Exception as error:
        cursor.execute(
        "ROLLBACK"
    )
        
    print(error)
    
    raise HTTPException(
        status_code=500,
        detail="Something went wrong. Please try again later."
    )
     
    
        

    

    

    


    


