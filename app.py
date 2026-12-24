from flask import Flask
from controllers import main

#database
from flask_mysqldb import MySQL
from config import Config

app = Flask(__name__, static_folder="static")
app.register_blueprint(main)

#database call
try:    
    app.config.from_object(Config)
    mysql = MySQL(app)
except(AttributeError):
    print("Connection Failed")


if __name__ == "__main__":
    app.run(debug=True, port=5000)
