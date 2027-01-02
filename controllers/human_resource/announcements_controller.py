from flask import flash, redirect, render_template, request, session, url_for

from model.announcement import add_announcement, get_announcements
from .. import main


@main.route('/human-resource/announcements', methods=['GET', 'POST'])
def hr_announcements():
    if request.method == 'POST':
        action = request.form.get('action', '')
        if action == 'post_announcement':
            add_announcement(
                session.get('fullname', 'HR Admin'),
                request.form.get('title', '').strip(),
                request.form.get('type', '').strip(),
                request.form.get('message', '').strip(),
            )
            flash('Announcement posted successfully.', 'success')
            return redirect(url_for('main.hr_announcements'))

    return render_template(
        'human_resource/announcements.html',
        announcements=get_announcements(),
    )
