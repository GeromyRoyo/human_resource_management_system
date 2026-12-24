from flask import render_template, request, redirect, url_for
from .. import main


@main.route('/employee/dashboard')
def dashboard():
    return render_template('employee/dashboard.html')
