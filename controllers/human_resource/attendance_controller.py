from flask import render_template, request
from .. import main


@main.route('/human-resource/attendance')
def hr_attendance():
    # TODO: query DTR records (optionally filtered by
    # request.args['q'], request.args['date'], request.args['status'])
    # and pass them to the template.
    return render_template('human_resource/attendance.html')
