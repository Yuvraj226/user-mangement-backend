from database.connection import conn, cursor


def create_audit_log_service(
    performed_by,
    target_user_id,
    action,
    description
):
    
    #raise Exception("Audit log failed")

    query = """
    INSERT INTO audit_logs
    (
        performed_by,
        target_user_id,
        action,
        description
    )
    VALUES (%s, %s, %s, %s)
    """

    values = (
        performed_by,
        target_user_id,
        action,
        description
    )

    cursor.execute(query, values)

    


def get_audit_logs_service():

    query = """
    SELECT * FROM audit_logs
    ORDER BY created_at DESC
    """

    cursor.execute(query)

    return cursor.fetchall()


def get_logs_by_user_service(user_id):

    query = """
    SELECT * FROM audit_logs
    WHERE performed_by = %s
    ORDER BY created_at DESC
    """

    cursor.execute(query, (user_id,))

    return cursor.fetchall()


def get_logs_by_action_service(action):

    query = """
    SELECT * FROM audit_logs
    WHERE action = %s
    """

    cursor.execute(query, (action,))

    return cursor.fetchall()