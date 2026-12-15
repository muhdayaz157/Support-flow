"""SupportFlow — Customer Support Management Platform (Spec-Driven Development).

Package layout (per docs/folder-structure.md):
  app/__init__.py          app factory + extensions (db, login_manager)
  app/models.py            User, Customer, Ticket, Comment
  app/auth/                login / register / logout + profile
  app/dashboard/           main dashboard + analytics
  app/tickets/             ticket CRUD, assignment, status/priority, comments
  app/customers/           customer CRUD
  app/errors.py            404 / 403 / 500 handlers
Templates live in app/templates/ (single folder, since Flask's template_folder
defaults to <package>/templates — blueprint-local folders caused the earlier
confusion). Run with:  python run.py   →   http://127.0.0.1:5000
"""
from datetime import datetime, timezone

from flask import Flask, render_template
from flask_login import LoginManager
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()
login_manager = LoginManager()
migrate = Migrate()


def create_app(config_overrides=None):
    """Application factory."""
    app = Flask(__name__)

    import os
    # Flask resolves sqlite:/// relative paths against instance_path
    # (<project>/instance). Flask only creates that folder at first use,
    # so ensure it exists before SQLAlchemy connects.
    os.makedirs(app.instance_path, exist_ok=True)
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    # NOTE: Flask-SQLAlchemy resolves relative sqlite:/// paths against
    # instance_path (<project>/instance), so the default file is
    # sqlite:///supportflow.db  ->  <project>/instance/supportflow.db
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv(
        'DATABASE_URL', 'sqlite:///supportflow.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['WTF_CSRF_ENABLED'] = True
    app.config['SESSION_COOKIE_HTTPONLY'] = True
    app.config['SESSION_COOKIE_SECURE'] = os.getenv('FLASK_ENV') == 'production'
    app.config['PERMANENT_SESSION_LIFETIME'] = 1800  # 30 minutes
    if config_overrides:
        app.config.update(config_overrides)

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please log in to access SupportFlow.'
    migrate.init_app(app, db)

    from app.auth.routes import auth_bp
    app.register_blueprint(auth_bp, url_prefix='/auth')

    from app.dashboard.routes import dashboard_bp
    app.register_blueprint(dashboard_bp)

    from app.tickets.routes import tickets_bp
    app.register_blueprint(tickets_bp, url_prefix='/tickets')

    from app.customers.routes import customers_bp
    app.register_blueprint(customers_bp, url_prefix='/customers')

    @app.context_processor
    def inject_globals():
        return {
            'year': datetime.now(timezone.utc).year,
            'unread_notification_count': 0,  # notifications arrive in a later phase
        }

    # Flask-WTF registers csrf_token only when CSRFProtect is initialized;
    # exposing the generator directly keeps {{ csrf_token() }} working in
    # templates that post plain (non-WTForms) forms.
    @app.context_processor
    def inject_csrf():
        from flask_wtf.csrf import generate_csrf
        return {'csrf_token': generate_csrf}

    @app.errorhandler(404)
    def not_found_error(_e):
        return render_template('errors/404.html'), 404

    @app.errorhandler(403)
    def forbidden_error(_e):
        return render_template('errors/403.html'), 403

    @app.errorhandler(500)
    def internal_error(_e):
        db.session.rollback()
        return render_template('errors/500.html'), 500

    with app.app_context():
        # Import models so all tables register before create_all
        from app import models  # noqa: F401
        db.create_all()

    return app
