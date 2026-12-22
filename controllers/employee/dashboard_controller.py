from flask import render_template, request, redirect, url_for
from .. import main
@main.route('/dashboard')
def dashboard():
    return render_template('employee/dashboard.html')