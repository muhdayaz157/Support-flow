"""Legacy entry point kept for `flask --app app run`. Prefer run.py."""
import os

from dotenv import load_dotenv

load_dotenv()

from app import create_app  # noqa: E402

app = create_app()

if __name__ == '__main__':
    app.run(debug=os.getenv('FLASK_ENV') != 'production', host='127.0.0.1', port=5000)
