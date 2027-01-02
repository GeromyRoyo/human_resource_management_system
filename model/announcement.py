from config import mysql


# Save one announcement (created_by = the HR who posted it)
def add_announcement(created_by, title, type, message):
    # Normalize the type to label case so the template pill colors match
    # (the form submits lowercase values like 'holiday', 'payroll')
    type = (type or 'General').strip().capitalize()

    cur = mysql.connection.cursor()
    cur.execute(
        """
        INSERT INTO announcements (created_by, title, type, message)
        VALUES (%s, %s, %s, %s)
        """,
        (created_by, title, type, message),
    )
    mysql.connection.commit()
    cur.close()
    return True


# All announcements, newest first
def get_announcements():
    cur = mysql.connection.cursor()
    cur.execute(
        """
        SELECT *
        FROM announcements
        ORDER BY timestamp DESC, id DESC
        """
    )
    announcements = cur.fetchall()
    cur.close()
    return announcements

def five_announcenment():
    cur = mysql.connection.cursor()
    cur.execute(
        '''
        SELECT * FROM announcements ORDER BY timestamp DESC, id DESC LIMIT 5
        '''
    )
    announcements = cur.fetchall()
    cur.close()
    return announcements