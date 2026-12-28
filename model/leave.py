from config import mysql

# Save one leave request
def add_leave(email, start, end, reason):
    cur = mysql.connection.cursor()
    cur.execute(
        "INSERT INTO leave_requests (email, start_date, end_date, reason) VALUES (%s, %s, %s, %s)",
        (email, start, end, reason),
    )
    mysql.connection.commit()
    cur.close()

# Get one employee's requests, newest first
def get_my_leaves(email):
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM leave_requests WHERE email=%s ORDER BY id DESC", (email,))
    leaves = cur.fetchall()
    cur.close()
    return leaves
# All requests with the employee's name, newest first
def get_all_leaves():
    cur = mysql.connection.cursor()
    cur.execute("""
        SELECT leave_requests.*, accounts.fullname
        FROM leave_requests
        JOIN accounts ON accounts.email = leave_requests.email
        ORDER BY leave_requests.id DESC
    """)
    leaves = cur.fetchall()
    cur.close()
    return leaves

# Approve or reject a request that's still pending
def set_leave_status(leave_id, status):
    cur = mysql.connection.cursor()
    cur.execute("UPDATE leave_requests SET status=%s WHERE id=%s AND status='Pending'", (status, leave_id))
    mysql.connection.commit()
    cur.close()