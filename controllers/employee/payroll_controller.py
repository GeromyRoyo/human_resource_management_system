from flask import render_template
from .. import main


@main.route('/employee/payroll')
def payroll():
    return render_template('employee/payroll.html')
