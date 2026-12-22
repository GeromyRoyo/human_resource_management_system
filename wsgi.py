"""WSGI entry point for production servers.

Run in production (Windows):
    pip install -r requirements.txt
    waitress-serve --port=8000 wsgi:app

Run in production (Linux/macOS):
    gunicorn wsgi:app

Or simply:
    python wsgi.py
"""

from app import app as application

app = application  # servers look for either `app` or `application`

if __name__ == "__main__":
    try:
        from waitress import serve
    except ImportError:
        # Waitress not installed: fall back to Flask's development server.
        application.run(host="127.0.0.1", port=8000)
    else:
        serve(application, host="127.0.0.1", port=8000)
