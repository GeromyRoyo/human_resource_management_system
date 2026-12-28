from flask import render_template
from .. import main


@main.route('/human-resource/dashboard')
def hr_dashboard():
    return render_template('human_resource/dashboard.html')
