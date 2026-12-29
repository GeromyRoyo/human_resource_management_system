from flask import render_template, request, redirect, url_for
from .. import main


@main.route('/human-resource/employees', methods=['GET', 'POST'])
def hr_employees():
    if request.method == 'POST':
        # TODO: update the employee's position in the DB from
        # request.form['employee_id'] + request.form['new_position']
        # (request.form['action'] == 'promote').
        action = request.form.get('action', '')
        if action == 'promote':
            return redirect(url_for('main.hr_employees'))
        if action == 'add_employee':
            # TODO: insert the new employee into the DB from
            # request.form['fullname'], ['email'], ['department'],
            # ['position'].
            return redirect(url_for('main.hr_employees'))
    return render_template('human_resource/employees.html')
