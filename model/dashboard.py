from config import mysql


# employee dashboard stats for one employee:
# present/on_leave = all-time counts from attendance,
# total_salary = sum of all payroll rows for that employee
def dashboard_employee(email):
    stats = {'present': 0, 'total_salary': 0, 'on_leave': 0}

    if not email:
        return stats

    cur = mysql.connection.cursor()

    # Attendance counts by status
    keymap = {
        'Present': 'present',
        'On leave': 'on_leave',
    }
    cur.execute(
        """
        SELECT status, COUNT(*) AS total
        FROM attendance
        WHERE email = %s
        GROUP BY status
        """,
        (email,),
    )
    for row in cur.fetchall():
        key = keymap.get(row['status'])
        if key:
            stats[key] = row['total']

    # Overall salary from payroll (0 when there are no payroll rows)
    cur.execute(
        """
        SELECT SUM(salary) AS total_salary
        FROM payroll
        WHERE email = %s
        """,
        (email,),
    )
    row = cur.fetchone()
    if row and row['total_salary'] is not None:
        stats['total_salary'] = row['total_salary']

     #checking for leave    
    cur.execute('''
            SELECT status, COUNT(*) AS total_leave 
            FROM leave_requests WHERE email = %s 
         ''', (email,))
    row = cur.fetchone()
    if row['total_leave'] is not None:
        stats['on_leave'] = row['total_leave']

    cur.close()
    return stats
