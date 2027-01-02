from flask import render_template, request, redirect, url_for, session
from .. import main
from model.dashboard import dashboard_employee
from model.announcement import five_announcenment

@main.route('/employee/dashboard', methods=["GET"])
def dashboard():
    email = session.get('email', '')
    return render_template(
        'employee/dashboard.html', 
        stats=dashboard_employee(email),
        announcement=five_announcenment()
    ) 
