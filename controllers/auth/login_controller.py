from flask import render_template, request, redirect, url_for
from .. import main


@main.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # TODO: verify credentials (email = request.form['email'],
        # password = request.form['password']), then log the user in.
        email = request.form.get('email', '')
        password = request.form.get('password', '')
        if email and password:
            return redirect(url_for('main.login'))
    return render_template('auth/login.html')


@main.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        # TODO: create the account from request.form
        # (full_name, email, password, confirm_password),
        # then redirect to login.
        return redirect(url_for('main.login'))
    return render_template('auth/register.html')


