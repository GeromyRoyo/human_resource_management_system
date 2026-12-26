from flask import render_template, request, redirect, url_for, flash
from .. import main
from model.login import check_account, register_account, login_account

#forms validation
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, Length, EqualTo  

@main.route('/', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if request.method == 'POST':
        if form.validate_on_submit():
            email = form.email.data
            password = form.password.data
            if login_account(email, password): 
                return render_template('employee/dashboard.html')   
            else:
                flash('Invalid email or password.', 'error')
    return render_template('auth/login.html', form=form)


@main.route('/register', methods=['GET', 'POST'])
def register():
    form = RegisterForm()
    if request.method == 'POST':
        if form.validate_on_submit():
            fullname = form.fullname.data
            email = form.email.data
            password = form.password.data

            if check_account(email):
                flash('Email already registered', 'error')
                return render_template('auth/register.html', form=form)
            if register_account(fullname, email, password):
                return redirect(url_for('main.login'))
    return render_template('auth/register.html', form=form)


class LoginForm(FlaskForm):
    email = StringField('email', validators=[DataRequired(), Email()])
    password = PasswordField('password', validators=[DataRequired(), Length(min=5)])
    submit = SubmitField('submit')


class RegisterForm(FlaskForm):
    fullname = StringField('fullname', validators=[DataRequired(), Length(min=3, max=100)])
    email = StringField('email', validators=[DataRequired(), Email()])
    password = PasswordField('password', validators=[DataRequired(), Length(min=5)])
    confirm = PasswordField('confirm', validators=[DataRequired(), EqualTo('password', message='Password not match')])
    submit = SubmitField('submit')