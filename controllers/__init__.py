from flask import Blueprint

from config import mysql

main = Blueprint('main', __name__)

from . import auth, employee, human_resource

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
