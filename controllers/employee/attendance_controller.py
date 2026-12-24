from flask import render_template, request, redirect, url_for
from .. import main


@main.route('/employee/attendance', methods=['GET', 'POST'])
def attendance():
    if request.method == 'POST':
        # TODO: record clock in/out based on request.form['action']
        # ('clock_in' or 'clock_out') for the logged-in employee.
        action = request.form.get('action', '')
        if action in ('clock_in', 'clock_out'):
            return redirect(url_for('main.attendance'))
    return render_template('employee/attendance.html')
