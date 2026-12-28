from flask import render_template, redirect, url_for, flash, session
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, Length, EqualTo
from .. import main
from model.login import check_account, register_account, login_account


# Rules for the login form
class LoginForm(FlaskForm):
    email = StringField('email', validators=[DataRequired(), Email()])
    password = PasswordField('password', validators=[DataRequired(), Length(min=5)])
    submit = SubmitField('submit')


# Rules for the register form
class RegisterForm(FlaskForm):
    fullname = StringField('fullname', validators=[DataRequired(), Length(min=3, max=100)])
    email = StringField('email', validators=[DataRequired(), Email()])
    password = PasswordField('password', validators=[DataRequired(), Length(min=5)])
    confirm = PasswordField('confirm', validators=[DataRequired(), EqualTo('password', message='Passwords do not match')])
    submit = SubmitField('submit')


@main.route('/', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        account = login_account(form.email.data, form.password.data)
        if account:
            session.clear()
            session['email'] = account['email']
            session['fullname'] = account['fullname']   # shown in the sidebar
            session['position'] = account['position']
            # HR positions go to the HR dashboard
            page = 'main.hr_dashboard' if account['position'].startswith('HR') else 'main.dashboard'
            return redirect(url_for(page))
        flash('Invalid email or password.', 'error')
    return render_template('auth/login.html', form=form)


@main.route('/register', methods=['GET', 'POST'])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        if check_account(form.email.data):
            flash('Email already registered', 'error')
        else:
            register_account(form.fullname.data, form.email.data, form.password.data)
            flash('Account created. You can log in now.', 'success')
            return redirect(url_for('main.login'))
    return render_template('auth/register.html', form=form)


@main.route('/logout')
def logout():
    session.clear()  # forget the user
    return redirect(url_for('main.login'))