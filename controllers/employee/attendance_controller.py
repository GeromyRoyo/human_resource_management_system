from datetime import date

from flask import flash, redirect, render_template, request, session, url_for

from model.attendance import clock_in, clock_out, get_monthly_stats, get_today_record, display_attendance
from .. import main


@main.route('/employee/attendance', methods=['GET', 'POST'])
def attendance():
    email = session.get('email', '')
    fullname = session.get('fullname', '')

    if request.method == 'POST':
        action = request.form.get('action', '')
        today = get_today_record(email) if email else None

        if action == 'clock_in':
            if today and today['time_in']:
                flash('You already clocked in today.', 'error')
            elif email:
                clock_in(email, fullname)
                flash('Clocked in successfully.', 'success')
        elif action == 'clock_out':
            if not today or not today['time_in']:
                flash('Please clock in first.', 'error')
            elif today['time_out']:
                flash('You already clocked out today.', 'error')
            else:
                clock_out(email)
                flash('Clocked out successfully.', 'success')

        return redirect(url_for('main.attendance'))

    return render_template(
        'employee/attendance.html',
        today=get_today_record(email) if email else None,
        today_date=date.today(),
        records=display_attendance(email) if email else [],
        stats=get_monthly_stats(email)
    )
