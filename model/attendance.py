from datetime import date, datetime, time, timedelta
from decimal import Decimal

from config import mysql

# Work schedule (matches the Working hours panel on the attendance page)
OPENING_TIME = time(8, 0)


def _as_time(value):
    # MySQLdb returns TIME columns as timedelta (time since midnight);
    # normalize them to datetime.time so templates can use strftime().
    if isinstance(value, timedelta):
        return (datetime.min + value).time()
    return value


# Find today's DTR row for one employee (None if not clocked in yet)
def get_today_record(email):
    cur = mysql.connection.cursor()
    cur.execute(
        "SELECT * FROM attendance WHERE email = %s AND date = %s",
        (email, date.today()),
    )
    record = cur.fetchone()
    cur.close()
    if record:
        record['time_in'] = _as_time(record.get('time_in'))
        record['time_out'] = _as_time(record.get('time_out'))
    return record


# Clock in: insert today's row with the current time.
# Status is 'Late' when the employee clocks in after 8:00 AM, else 'Present'.
def clock_in(email, fullname):
    now = datetime.now().time().replace(microsecond=0)
    status = 'Late' if now > OPENING_TIME else 'Present'

    cur = mysql.connection.cursor()
    cur.execute(
        """
        INSERT INTO attendance (email, fullname, date, time_in, status)
        VALUES (%s, %s, %s, %s, %s)
        """,
        (email, fullname, date.today(), now, status),
    )
    mysql.connection.commit()
    cur.close()
    return get_today_record(email)


# Clock out: fill time_out + total_hours on today's row.
# Total hours = time_out - time_in (only clock in/out are recorded).
def clock_out(email):
    record = get_today_record(email)
    if not record or not record['time_in'] or record['time_out']:
        return record

    out_dt = datetime.now().replace(microsecond=0)
    in_dt = datetime.combine(record['date'], record['time_in'])

    worked = out_dt - in_dt
    if worked.total_seconds() < 0:
        worked = timedelta(0)
    total_hours = Decimal(str(worked.total_seconds() / 3600)).quantize(Decimal('0.01'))

    cur = mysql.connection.cursor()
    cur.execute(
        """
        UPDATE attendance
        SET time_out = %s, total_hours = %s, status = %s
        WHERE id = %s
        """,
        (out_dt.time(), total_hours, record['status'] or 'Present', record['id']),
    )
    mysql.connection.commit()
    cur.close()
    return get_today_record(email)


# This month's status counts for the summary cards on the attendance page
def get_monthly_stats(email):
    stats = {'present': 0, 'late': 0, 'on_leave': 0,}
    if not email:
        return stats

    keymap = {
        'Present': 'present',
        'Late': 'late',
        'On leave': 'on_leave',
    }

    cur = mysql.connection.cursor()
    cur.execute(
        """
        SELECT status, COUNT(*) AS total
        FROM attendance
        WHERE email = %s
          AND YEAR(date) = YEAR(CURDATE())
          AND MONTH(date) = MONTH(CURDATE())
        GROUP BY status
        """,
        (email,),
    )
    for row in cur.fetchall():
        key = keymap.get(row['status'])
        if key:
            stats[key] = row['total']

    #checking for on leave
    cur.execute('''
        SELECT status, COUNT(*) AS total_leave 
        FROM leave_requests WHERE email = %s AND MONTH(start_date) = MONTH(CURDATE())
     ''', (email,))
    row = cur.fetchone()
    if row['total_leave'] is not None:
      stats['on_leave'] = row['total_leave']
    cur.close()
    return stats


# All attendance records for one employee, newest date first
def display_attendance(email):
    cur = mysql.connection.cursor()
    cur.execute(
        """
        SELECT * FROM attendance
        WHERE email = %s
        ORDER BY date DESC
        """,
        (email,),
    )
    records = cur.fetchall()
    cur.close()
    for record in records:
        record['time_in'] = _as_time(record.get('time_in'))
        record['time_out'] = _as_time(record.get('time_out'))
    return records


#display attendance daily for HR monitoring
def daily_attendance():
    cur = mysql.connection.cursor()
    cur.execute('''
        SELECT accounts.email, accounts.position, accounts.fullname,
        attendance.date, attendance.time_in, attendance.time_out,
        attendance.total_hours, attendance.status
        FROM accounts JOIN attendance on accounts.email = attendance.email AND DATE(date) = CURDATE()
     ''')
    records = cur.fetchall()
    cur.close()

    for record in records:
        record['time_in'] = _as_time(record.get('time_in'))
        record['time_out'] = _as_time(record.get('time_out'))

    return records

def  daily_stats():
    stats = {'present': 0, 'late': 0, 'on_leave': 0,}
    keymap = {
            'Present': 'present',
            'Late': 'late',
            'On leave': 'on_leave',
    }
    cur = mysql.connection.cursor()
    cur.execute('''
        SELECT status, COUNT(*) AS total 
        FROM attendance WHERE DATE(date) = CURDATE()
        GROUP BY status
     ''')
    for record in cur.fetchall():
        key = keymap.get(record['status'])
        if key:
            stats[key] = record['total']
    cur.close()
    return stats