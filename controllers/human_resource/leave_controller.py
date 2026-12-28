from flask import render_template, request, redirect, url_for
from flask_wtf import FlaskForm
from .. import main
from model.leave import get_all_leaves, set_leave_status


@main.route('/human-resource/leave', methods=['GET', 'POST'])
def hr_leave():
    form = FlaskForm()  # only used for form security
    if form.validate_on_submit():
        status = request.form.get('status')  # which button was clicked
        if status in ('Approved', 'Rejected'):
            set_leave_status(request.form.get('leave_id'), status)
        return redirect(url_for('main.hr_leave'))
    return render_template('human_resource/leave.html', form=form, leaves=get_all_leaves())