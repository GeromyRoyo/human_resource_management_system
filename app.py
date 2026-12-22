from flask import Flask
from controllers import main

app = Flask(__name__, static_folder="static")
app.register_blueprint(main)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
