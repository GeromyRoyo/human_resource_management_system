from flask_mysqldb import MySQL

class Config:
    SECRET_KEY = 'elec4_final_requirements'
    MYSQL_HOST = 'localhost'
    MYSQL_USER = 'root'
    MYSQL_PASSWORD = ''
    MYSQL_DB = 'elec4'
    MYSQL_CURSORCLASS = 'DictCursor'

mysql = MySQL()