import logging

from flask import Flask

from controllers import main


class HideDevServerWarning(logging.Filter):
    """Hide Werkzeug's 'development server' warning for local development."""

    def filter(self, record):
        return "development server" not in record.getMessage()


logging.getLogger("werkzeug").addFilter(HideDevServerWarning())

app = Flask(__name__, static_folder="static")
app.debug = False
# Templates and static files still refresh in the browser with debug off:
# edited .html/.css files are picked up on the next request (no restart,
# no Ctrl+F5). Only .py code changes require restarting the server.
app.config["TEMPLATES_AUTO_RELOAD"] = True
app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 0
app.register_blueprint(main)

if __name__ == "__main__":
    app.run(debug=False)
