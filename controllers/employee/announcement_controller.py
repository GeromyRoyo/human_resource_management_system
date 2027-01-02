from flask import render_template

from model.announcement import get_announcements
from .. import main


@main.route('/employee/announcements')
def announcements():
    return render_template(
        'employee/announcements.html',
        announcements=get_announcements(),
    )
