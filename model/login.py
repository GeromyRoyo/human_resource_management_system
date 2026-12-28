from config import mysql
from werkzeug.security import check_password_hash, generate_password_hash

# Find one account by email (gives None if there's none)
def check_account(email):
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM accounts WHERE email=%s", (email,))
    account = cur.fetchone()
    cur.close()
    return account

# Give back the account only if the password matches
def login_account(email, password):
    account = check_account(email)
    if account and check_password_hash(account['password'], password):
        return account
    return None

# Save a new employee (note: no quotes around position)
def register_account(fullname, email, password):
    cur = mysql.connection.cursor()
    cur.execute(
        "INSERT INTO accounts (fullname, email, password, position) VALUES (%s, %s, %s, %s)",
        (fullname, email, generate_password_hash(password), 'Employee'),
    )
    mysql.connection.commit()
    cur.close()
    return True