from database.connection import (
    cursor
)

def get_user_by_id_service(user_id):

    query = """
    SELECT *
    FROM users
    WHERE id = %s
    """

    cursor.execute(
        query,
        (user_id,)
    )

    return cursor.fetchone()

def check_email_used_by_other_user_service(
    email,
    user_id
):

    query = """
    SELECT *
    FROM users
    WHERE email = %s
    AND id != %s
    """

    cursor.execute(
        query,
        (
            email,
            user_id
        )
    )

    return cursor.fetchone()


def get_user_by_email_service(email):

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