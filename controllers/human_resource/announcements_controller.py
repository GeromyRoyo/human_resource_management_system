from flask import render_template, request, redirect, url_for
from .. import main


@main.route('/human-resource/announcements', methods=['GET', 'POST'])
def hr_announcements():
    if request.method == 'POST':
        # TODO: insert the announcement into the DB from
        # request.form['title'], request.form['type'],
        # request.form['message'] (request.form['action']
        # == 'post_announcement'), then redirect back here.
        action = request.form.get('action', '')
        if action == 'post_announcement':
            return redirect(url_for('main.hr_announcements'))
    return render_template('human_resource/announcements.html')
