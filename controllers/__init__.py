from flask import Blueprint, request, session, redirect, url_for
from config import mysql

main = Blueprint('main', __name__)


# NEW: runs before every page and checks who is allowed in
@main.before_request
def protect_pages():
    # login and register are open to everyone
    if request.endpoint in ('main.login', 'main.register'):
        return
    # not logged in? go to the login page
    if 'email' not in session:
        return redirect(url_for('main.login'))
    # employees can't open HR pages
    if request.path.startswith('/human-resource') and not session['position'].startswith('HR'):
        return redirect(url_for('main.dashboard'))


from . import auth, employee, human_resource


# Test page for the database connection
@main.route('/db')
def connection():
    try:
        cur = mysql.connection.cursor()
        cur.execute("SELECT DATABASE()")
        result = cur.fetchone()
        cur.close()
        return f"Database Connection Success {result}"
    except Exception as exc:
        return f"Database Connection Failed: {exc}", 500