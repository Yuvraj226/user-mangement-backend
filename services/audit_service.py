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

    


def get_audit_logs_service(
    user_id=None,
    action=None
):

    query = """
    SELECT *
    FROM audit_logs
    WHERE 1=1
    """

    values = []

    if user_id:

        query += """
        AND performed_by = %s
        """

        values.append(user_id)

    if action:

        query += """
        AND action = %s
        """

        values.append(action)

    query += """
    ORDER BY created_at DESC
    """

    cursor.execute(
        query,
        tuple(values)
    )

    return cursor.fetchall()