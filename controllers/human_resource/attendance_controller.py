from flask import render_template, request
from .. import main
from model.attendance import daily_attendance, daily_stats

@main.route('/human-resource/attendance')
def hr_attendance():
    return render_template('human_resource/attendance.html', records=daily_attendance(), stats=daily_stats())
