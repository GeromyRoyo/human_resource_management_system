from config import mysql
from werkzeug.security import check_password_hash, generate_password_hash

def login_account(email, password):
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM accounts WHERE email=%s", (email,))
    account = cur.fetchone()
    cur.close()
    if account and check_password_hash(account['password'], password):
        return account
    return None

def register_account(fullname, email, password):
    cur = mysql.connection.cursor()
    hash = generate_password_hash(password)
    query = '''
        INSERT INTO accounts (fullname, email, password,'position')
        values(%s,%s,%s,%s)
    '''
    cur.execute(query, (fullname,email,hash, 'Employee'))
    mysql.connection.commit()
    cur.close()
    return True

def check_account(email):
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM accounts WHERE email=%s", (email,))
    account = cur.fetchone()
    cur.close()
    return account