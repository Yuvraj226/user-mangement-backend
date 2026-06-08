from database.connection import (
    cursor
)

def check_email_exists_service(email):

    query = """
    SELECT *
    FROM users
    WHERE email = %s
    """

    cursor.execute(
        query,
        (email,)
    )

    return cursor.fetchone()


def check_login_user_service(email):

    query = """
    SELECT *
    FROM users
    WHERE email = %s
    """

    cursor.execute(
        query,
        (email,)
    )

    return cursor.fetchone()