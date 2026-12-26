from flask import Flask

from config import Config, mysql

app = Flask(__name__, static_folder="static")
app.config.from_object(Config)
mysql.init_app(app)

from controllers import main

app.register_blueprint(main)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
