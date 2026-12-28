from flask import render_template, redirect, url_for, flash, session
from flask_wtf import FlaskForm
from wtforms import DateField, TextAreaField
from wtforms.validators import DataRequired, Length
from .. import main
from model.leave import add_leave, get_my_leaves


# Rules for the leave form
class LeaveForm(FlaskForm):
    start_date = DateField(validators=[DataRequired()])
    end_date = DateField(validators=[DataRequired()])
    reason = TextAreaField(validators=[DataRequired(), Length(max=500)])


# This function's name is what 'main.leave' points to
@main.route('/employee/leave', methods=['GET', 'POST'])
def leave():
    form = LeaveForm()
    if form.validate_on_submit():
        if form.end_date.data < form.start_date.data:
            flash('End date cannot be before start date.')
        else:
            add_leave(session['email'], form.start_date.data, form.end_date.data, form.reason.data)
            flash('Leave request submitted.')
            return redirect(url_for('main.leave'))
    return render_template('employee/leave.html', form=form, leaves=get_my_leaves(session['email']))