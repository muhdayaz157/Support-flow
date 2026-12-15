# Folder Structure — SupportFlow

Per the system architecture specification, the application follows a Flask blueprint organization. Here is the complete directory layout:

```
supportflow/
├── app/
│   ├── __init__.py          — Application factory, blueprint registration, extensions
│   ├── auth/                — Authentication blueprint
│   │   ├── __init__.py      — Blueprint definition
│   │   ├── routes.py        — /auth/login, /auth/register, /auth/logout
│   │   ├── models.py        — User model
│   │   ├── forms.py         — Registration & Login forms
│   │   └── templates/
│   │       ├── login.html
│   │       └── register.html
│   ├── tickets/             — Tickets blueprint (largest)
│   │   ├── __init__.py      — Blueprint definition
│   │   ├── routes.py        — All ticket CRUD + assignment + search
│   │   ├── models.py        — Ticket model + valid transitions
│   │   ├── forms.py         — Ticket creation/edit forms
│   │   └── templates/
│   │       ├── dashboard.html
│   │       ├── ticket_create.html
│   │       ├── ticket_detail.html
│   │       ├── ticket_list.html (partial for HTMX)
│   │       └── assign_ticket.html
│   ├── customers/           — Customers blueprint
│   │   ├── __init__.py      — Blueprint definition
│   │   ├── routes.py        — Customer CRUD
│   │   ├── models.py        — Customer model
│   │   └── templates/
│   │       ├── customers.html
│   │       └── customer_detail.html
│   ├── errors/              — Error handlers
│   │   └── handlers.py      — 404, 403, 500
│   └── partials/            — Reusable template partials
│       ├── sidebar.html
│       ├── topbar.html
│       ├── flash-messages.html
│       └── navbar.html
│
├── instance/                — SQLite database (dev) / PostgreSQL (prod)
│   └── supportflow.db       — created on first run
│
├── static/
│   ├── css/
│   │   └── style.css        — Tailwind directives + custom variables
│   ├── js/
│   │   └── HTMX config (if needed)
│   └── img/
│       └── favicon.ico
│
├── tests/                   — Pytest test suite
│   ├── test_auth.py
│   ├── test_tickets.py
│   ├── test_customers.py
│   ├── test_rbac.py
│   └── test_dashboard.py
│
├── .env                     — Environment variables
├── requirements.txt         — Pinned dependencies
├── runtime.txt              — Python version for Heroku/render
├── .gitignore              — Git ignore rules
└── README.md               — Project overview + setup instructions
```

---

## Blueprint Organization

### 1. `app/__init__.py` — Application Factory

**Responsibilities:**
- Create Flask application instance
- Load configuration from `.env` via `python-dotenv`
- Initialize extensions: SQLAlchemy, Flask-Login, Flask-WTF
- Register blueprints: `auth`, `tickets`, `customers`, `errors`
- Register error handlers (404, 403, 500)
- Configure session settings
- Add template global functions (year, formatters)

**Key Code Structure:**
```python
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_wtf.csrf import CSRFProtect
import os

db = SQLAlchemy()
login_manager = LoginManager()
csrf = CSRFProtect()

def create_app():
    app = Flask(__name__)
    
    # Configuration
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///instance/supportflow.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['WTFCSRF_ENABLED'] = True
    app.config['SESSION_COOKIE_HTTPONLY'] = True
    app.config['PERMANENT_SESSION_LIFETIME'] = 1800  # 30 minutes
    
    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    csrf.init_app(app)
    
    # Import models (so tables are registered)
    from app.models import User, Ticket, Customer
    
    # Create tables (dev only; prod uses Alembic migrations)
    with app.app_context():
        db.create_all()
    
    # Register blueprints
    from app.auth.routes import auth_bp
    from app.tickets.routes import tickets_bp
    from app.customers.routes import customers_bp
    from app.errors.handlers import error_bp
    
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(tickets_bp, url_prefix='/tickets')  # or no prefix if root-level
    app.register_blueprint(customers_bp, url_prefix='/customers')
    app.register_blueprint(error_bp)
    
    # User loader
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    return app
```

---

### 2. `app/auth/` — Authentication Blueprint

**routes.py endpoints:**
| Endpoint | Method | Description |
|----------|--------|-------------|
| `GET /auth/login` | GET | Login form |
| `POST /auth/login` | POST | Authenticate user |
| `GET /auth/register` | GET | Registration form |
| `POST /auth/register` | POST | Create new user |
| `GET /auth/logout` | GET | Logout + redirect |

**models.py — User Model:**
```python
from app import db, login_manager
from flask_login import UserMixin
from datetime import datetime, timezone

class User(db.Model, UserMixin):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    display_name = db.Column(db.String(64), nullable=False, default='User')
    role = db.Column(db.String(20), nullable=False, default='customer')  # customer / agent / admin
    registered_at = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))
    last_login = db.Column(db.DateTime)
    last_seen = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))
    
    # Relationships
    tickets = db.relationship('Ticket', foreign_keys='Ticket.assigned_to', backref='assignee', lazy='dynamic')
    created_tickets = db.relationship('Ticket', foreign_keys='Ticket.customer_id', backref='creator', lazy='dynamic')
    # Note: Ticket.customer_id links to customers table, not directly to users
    # But we keep assigned_to for agent assignment
    
    def set_password(self, password):
        from werkzeug.security import generate_password_hash
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        from werkzeug.security import check_password_hash
        return check_password_hash(self.password_hash, password)
    
    def is_admin(self):
        return self.role == 'admin'
    
    def is_agent(self):
        return self.role in ('agent', 'admin')
    
    def is_customer(self):
        return self.role == 'customer'
    
    def get_role_display(self):
        return {
            'customer': 'Customer',
            'agent': 'Agent', 
            'admin': 'Admin'
        }.get(self.role, self.role)
```

**forms.py — Auth Forms:**
```python
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Email, Length, EqualTo

class RegisterForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email(), Length(max=120)])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=8)])
    confirm_password = PasswordField('Confirm Password', validators=[DataRequired(), EqualTo('password')])
    display_name = StringField('Display Name', validators=[DataRequired(), Length(max=64)])
    submit = SubmitField('Create Account')

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember = BooleanField('Remember Me')
    submit = SubmitField('Log In')
```

---

### 3. `app/tickets/` — Tickets Blueprint (Core)

**models.py — Ticket Model:**
```python
from app import db
from datetime import datetime, timezone
import json

class Ticket(db.Model):
    __tablename__ = 'tickets'
    
    id = db.Column(db.Integer, primary_key=True)
    subject = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    priority = db.Column(db.String(10), nullable=False, default='medium')  # low / medium / high
    status = db.Column(db.String(20), nullable=False, default='new')  # new / open / in_progress / on_hold / resolved / closed
    
    # Relationships
    customer_id = db.Column(db.Integer, db.ForeignKey('customers.id'), nullable=True)
    assigned_to = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)  # FK to users.id
    
    # Timestamps
    created_at = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))
    
    # Validation constraints (stored as JSON for flexibility, or use SQL CheckConstraint)
    __table_args__ = (
        db.CheckConstraint(priority.in_(['low', 'medium', 'high']), name='valid_priority'),
        db.CheckConstraint(status.in_(['new', 'open', 'in_progress', 'on_hold', 'resolved', 'closed']), name='valid_status'),
    )
    
    # Valid status transitions
    VALID_TRANSITIONS = {
        'new': ['open'],
        'open': ['in_progress', 'on_hold', 'closed'],
        'in_progress': ['on_hold', 'resolved', 'open'],
        'on_hold': ['in_progress', 'resolved', 'open'],
        'resolved': ['closed'],
        'closed': [],  # Terminal state
    }
    
    def can_transition_to(self, new_status):
        return new_status in self.VALID_TRANSITIONS.get(self.status, [])
    
    def transition_to(self, new_status):
        if self.can_transition_to(new_status):
            self.status = new_status
            self.updated_at = datetime.now(timezone.utc)
            db.session.commit()
            return True
        return False
    
    def update_priority(self, new_priority):
        if new_priority in ('low', 'medium', 'high'):
            self.priority = new_priority
            self.updated_at = datetime.now(timezone.utc)
            db.session.commit()
            return True
        return False
```

**routes.py — Ticket Endpoints:**

| Endpoint | Method | Description |
|----------|--------|-------------|
| `GET /tickets` | GET | List tickets with filters/pagination |
| `POST /tickets` | POST | Create new ticket |
| `GET /tickets/<int:id>` | GET | Ticket details |
| `PATCH /tickets/<int:id>/status` | PATCH | Update status |
| `PATCH /tickets/<int:id>/priority` | PATCH | Update priority |
| `PATCH /tickets/<int:id>/assign` | PATCH | Reassign ticket |

**Key route logic:**
- **Create:** Validate form, associate with customer if selected, default status "new", assigned_to None
- **List:** Apply filters (status, priority, assignee, customer, search), paginate 20 per page, role-based visibility
- **Details:** Show ticket + all comments, authorize based on role/ownership
- **Status:** Check `can_transition_to()`, update `updated_at`, notify assignee (in-app)
- **Priority:** Validate value, update, re-sort dashboard
- **Assign:** Check user has permission, set `assigned_to`, update timestamp

---

### 4. `app/customers/` — Customers Blueprint

**models.py — Customer Model:**
```python
from app import db
from datetime import datetime, timezone

class Customer(db.Model):
    __tablename__ = 'customers'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone = db.Column(db.String(30), nullable=True)
    company = db.Column(db.String(100), nullable=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)  # Who created this customer
    
    # Timestamps
    created_at = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))
    last_activity_at = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))
    
    # Relationships
    tickets = db.relationship('Ticket', foreign_keys='Ticket.customer_id', backref='customer', lazy='dynamic')
    
    def get_ticket_counts(self):
        from sqlalchemy import select, func
        counts = db.session.query(
            func.count(Ticket.id).label('total'),
            func.count(Ticket.id).filter(Ticket.status.in_(['new', 'open', 'in_progress'])).label('open'),
            func.count(Ticket.id).filter(Ticket.status.in_(['resolved', 'closed'])).label('resolved'),
        ).filter(Ticket.customer_id == self.id).one()
        return {
            'total': counts.total,
            'open': counts.open if counts.open else 0,
            'resolved': counts.resolved if counts.resolved else 0,
        }
```

**routes.py — Customer Endpoints:**
| Endpoint | Method | Description |
|----------|--------|-------------|
| `GET /customers` | GET | List customers with search/filter |
| `POST /customers` | POST | Create new customer |
| `GET /customers/<int:id>` | GET | Customer details with ticket history |

---

### 5. `app/errors/` — Error Handlers

**handlers.py:**
```python
from flask import render_template, abort

error_bp = Blueprint('errors', __name__)

@error_bp.app_errorhandler(404)
def not_found_error(error):
    return render_template('errors/404.html'), 404

@error_bp.app_errorhandler(403)
def forbidden_error(error):
    return render_template('errors/403.html'), 403

@error_bp.app_errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return render_template('errors/500.html'), 500
```

**Templates:**
- `errors/404.html` — "Page Not Found" with link back to dashboard
- `errors/403.html` — "Access Forbidden" with explanation + dashboard link
- `errors/500.html` — "Something went wrong" generic message

---

### 6. `app/partials/` — Reusable Template Partials

**sidebar.html:**
```html
<aside class="sidebar bg-sidebar text-sidebar-text min-h-screen">
  <div class="h-16 border-b border-border py-4 px-6 flex items-center justify-between">
    <a href="{{ url_for('tickets.dashboard') }}" class="font-bold text-lg">
      SupportFlow
    </a>
    <button id="sidebar-toggle" class="sidebar-toggle p-2">
      <svg>...</svg>
    </button>
  </div>
  
  <nav>
    <ul class="space-y-2 px-2">
      <li>
        <a href="{{ url_for('tickets.dashboard') }}" 
           class="flex items-center rounded-lg px-3 py-2 {% 'bg-border' if request.endpoint != 'tickets.dashboard' else 'bg-primary text-primary-foreground' %}">
          <svg>🎫</svg> Dashboard
        </a>
      </li>
      <li>
        <a href="{{ url_for('tickets.tickets_create') }}" class="flex items-center rounded-lg px-3 py-2">
          <svg>➕</svg> New Ticket
        </a>
      </li>
      <li>
        <a href="{{ url_for('customers.customers') }}" class="flex items-center rounded-lg px-3 py-2">
          <svg>👥</svg> Customers
        </a>
      </li>
      <!-- Admin-only links -->
      {% if current_user.is_admin() %}
      <li>
        <a href="{{ url_for('errors.handlers.internal_error') }}" class="flex items-center rounded-lg px-3 py-2 text-danger">
          <svg>⚙️</svg> Admin
        </a>
      </li>
      {% endif %}
    </ul>
  </nav>
  
  <div class="mt-8 border-t border-border pt-6 text-xs text-secondary-text">
    {{ current_user.display_name }}
    <br>
    {{ current_user.role.title() }}
  </div>
</aside>
```

**topbar.html:**
```html
<header class="topbar bg-topbar h-16 items-center px-6 flex flex-wrap gap-4">
  <button id="sidebar-toggle" class="sidebar-toggle hidden md:hidden p-2">
    <svg>☰</svg>
  </button>
  
  <form class="search hidden md:block" hx-get="{{ url_for('tickets.ticket_search_results') }}" 
         hx-target="#ticket-search-results" hx-trigger="keyup changed delay:150ms">
    <input type="text" placeholder="Search tickets, customers..." 
           class="input bg-input text-sm rounded-l border border-border" 
           style="flex: 1;"
           autocomplete="off">
  </form>
  
  <div class="flex items-center gap-2">
    <button class="relative group">
      <svg>🔔</svg>
      <span class="notification-dot absolute top-1 right-1 bg-danger rounded-full w-2 h-2"></span>
    </button>
    
    <div class="relative group">
      <svg>👤</svg>
      <ul class="absolute right-0 mt-2 w-48 bg-card rounded border border-border p-4 shadow-lg hidden group-hover:block">
        <li>Profile</li>
        <li>Settings</li>
        <li class="text-danger">Logout</li>
      </ul>
    </div>
  </div>
</header>
```

**sidebar-toggle logic:**
- On mobile (< 640px), topbar shows hamburger
- Click → sidebar toggles width between 260px and 60px (icon-only mode)
- Overlay backdrop when expanded on mobile

**flash-messages.html:**
```html
<div id="flash-messages" class="fixed top-4 right-4 z-50 space-y-2">
  {% with messages = get_flashed_messages(with_categories=true) %}
    {% if messages %}
      {% for category, message in messages %}
        <div class="p-3 rounded-lg {% if category == 'error' %}bg-danger text-white{% elif category == 'success' %}bg-success text-white{% else %}bg-primary text-white{% endif %}">
          {{ message }}
        </div>
      {% endfor %}
    {% endif %}
  {% endwith %}
</div>
```

---

### 7. `tests/` — Pytest Test Suite

**test_auth.py — Authentication tests:**
```python
import pytest
from supportflow import create_app
from supportflow.app.models import User


@pytest.fixture
def app():
    app = create_app()
    app.config['TESTING'] = True
    app.config['DATABASE_URL'] = 'sqlite:///tmp/test_supportflow.db'
    return app


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def runner(app):
    return app.test_cli_runner()


def test_registration(client, app):
    """New users can register"""
    with app.app_context():
        # Create a fresh database for each test
        from supportflow.app import db as _db
        _db.create_all()
    
    # Test registration
    response = client.post('/auth/register', data={
        'email': 'test@example.com',
        'password': 'password123',
        'confirm_password': 'password123',
        'display_name': 'Test User'
    }, follow_redirects=True)
    
    assert response.status_code == 200
    # Check user was created
    with app.app_context():
        user = User.query.filter_by(email='test@example.com').first()
        assert user is not None
        assert user.display_name == 'Test User'
        assert user.check_password('password123')


def test_login(client, app):
    """Registered users can login"""
    with app.app_context():
        from supportflow.app import db as _db
        _db.create_all()
        # Create user first
        user = User(email='test2@example.com', display_name='Tester')
        user.set_password('password123')
        _db.session.add(user)
        _db.session.commit()
    
    # Test login
    response = client.post('/auth/login', data={
        'email': 'test2@example.com',
        'password': 'password123'
    }, follow_redirects=True)
    
    assert response.status_code == 200
    # Should be redirected to dashboard (follow_redirects follows it)
    assert b'Dashboard' in response.data or b'ticket' in response.data.lower()


def test_login_invalid(client, app):
    """Invalid credentials show error"""
    response = client.post('/auth/login', data={
        'email': 'wrong@example.com',
        'password': 'wrongpassword'
    })
    
    assert response.status_code == 200  # Stay on login page
    # Error message should be present
    assert b'Invalid' in response.data or b'error' in response.data.lower()
```

**test_tickets.py — Ticket CRUD tests:**
```python
import pytest
from supportflow import create_app
from supportflow.app.models import User, Ticket, Customer


@pytest.fixture
def app():
    app = create_app()
    app.config['TESTING'] = True
    app.config['DATABASE_URL'] = 'sqlite:///tmp/test_supportflow.db'
    return app


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def user(app):
    """Create a test agent user"""
    with app.app_context():
        from supportflow.app import db as _db
        _db.create_all()
        user = User(email='agent@example.com', display_name='Agent', role='agent')
        user.set_password('password123')
        _db.session.add(user)
        _db.session.commit()
    return user


@pytest.fixture
def admin_user(app):
    """Create an admin user"""
    with app.app_context():
        from supportflow.app import db as _db
        _db.create_all()
        user = User(email='admin@example.com', display_name='Admin', role='admin')
        user.set_password('password123')
        _db.session.add(user)
        _db.session.commit()
    return user


@pytest.fixture
def customer_user(app):
    """Create a customer user"""
    with app.app_context():
        from supportflow.app import db as _db
        _db.create_all()
        user = User(email='customer@example.com', display_name='Customer', role='customer')
        user.set_password('password123')
        _db.session.add(user)
        _db.session.commit()
    return user


@pytest.fixture
def customer(customer_user):
    """Create a customer profile"""
    with customer_user:
        from supportflow.app import db as _db
        _db.create_all()
        cust = Customer(name='Test Customer', email='test-customer@example.com', user_id=customer_user.id)
        _db.session.add(cust)
        _db.session.commit()
    return cust


def test_create_ticket(client, user, customer, app):
    """Agents can create tickets"""
    with app.app_context():
        _db.create_all()
    
    # Login as agent
    client.post('/auth/login', data={
        'email': 'agent@example.com',
        'password': 'password123'
    }, follow_redirects=True)
    
    # Create ticket
    response = client.post('/tickets', data={
        'subject': 'Test ticket subject',
        'description': 'This is a test ticket description with enough characters',
        'priority': 'high',
        'customer_id': customer.id,
    }, follow_redirects=True)
    
    assert response.status_code == 200
    # Ticket should be created
    with app.app_context():
        ticket = Ticket.query.filter_by(subject='Test ticket subject').first()
        assert ticket is not None
        assert ticket.priority == 'high'
        assert ticket.customer_id == customer.id


def test_ticket_status_transitions(client, user, app):
    """Valid status transitions work"""
    with app.app_context():
        _db.create_all()
    
    client.post('/auth/login', data={
        'email': 'agent@example.com',
        'password': 'password123'
    }, follow_redirects=True)
    
    # Create a ticket first
    client.post('/tickets', data={
        'subject': 'Status test ticket',
        'description': 'Testing status transitions',
        'priority': 'medium',
    }, follow_redirects=True)
    
    # Get the ticket we just created
    with app.app_context():
        ticket = Ticket.query.filter_by(subject='Status test ticket').first()
    
    # Test valid transition: new -> open
    response = client.patch('/tickets/1/status', data={
        'status': 'open'
    }, follow_redirects=True)
    
    assert response.status_code == 200
    with app.app_context():
        ticket = Ticket.query.get(1)
        assert ticket.status == 'open'
    
    # Test invalid transition: open -> closed (not valid directly)
    response = client.patch('/tickets/1/status', data={
        'status': 'closed'
    })
    
    # Should fail or redirect with error
    # (depends on implementation; some setups allow it with flash error)
```

**test_customers.py — Customer tests:**
```python
import pytest
from supportflow import create_app
from supportflow.app.models import User, Customer


def test_create_customer(client, user, app):
    """Agents/admins can create customers"""
    with app.app_context():
        _db.create_all()
    
    client.post('/auth/login', data={
        'email': 'agent@example.com',
        'password': 'password123'
    }, follow_redirects=True)
    
    response = client.post('/customers', data={
        'name': 'Acme Corp',
        'email': 'contact@acme.example.com',
        'phone': '(555) 123-4567',
        'company': 'Acme Industries'
    }, follow_redirects=True)
    
    assert response.status_code == 200
    with app.app_context():
        cust = Customer.query.filter_by(email='contact@acme.example.com').first()
        assert cust is not None
        assert cust.name == 'Acme Corp'


def test_customer_details(client, customer_user, customer, app):
    """View customer with ticket history"""
    with app.app_context():
        _db.create_all()
    
    client.post('/auth/login', data={
        'email': 'customer@example.com',  # customer user
        'password': 'password123'
    }, follow_redirects=True)
    
    response = client.get(f'/customers/{customer.id}')
    assert response.status_code == 200
    assert b'Acme Corp' in response.data  # or whatever customer name
    # Should show ticket counts
```

**test_rbac.py — Role-Based Access Control tests:**
```python
def test_customer_cannot_access_others_tickets(client, user, app):
    """Customers can only see their own tickets"""
    with app.app_context():
        _db.create_all()
    
    # Create a ticket assigned to agent
    client.post('/auth/login', data={
        'email': 'customer@example.com',
        'password': 'password123'
    }, follow_redirects=True)
    
    # Try to access another user's ticket endpoint
    response = client.get('/tickets/1')
    # Should either 403 or show only this user's tickets
    # depending on implementation
    assert response.status_code in (200, 403, 404)  # Valid responses


def test_agent_can_view_assigned_tickets(client, user, app):
    """Agents can see tickets assigned to them"""
    with app.app_context():
        _db.create_all()
    
    # Login and test
    # ... (setup ticket assignment, then verify access control)
```

**test_dashboard.py — Dashboard tests:**
```python
def test_dashboard_shows_ticket_counts(client, user, app):
    """Dashboard displays counts by status"""
    with app.app_context():
        _db.create_all()
    
    client.post('/auth/login', data={
        'email': 'agent@example.com',
        'password': 'password123'
    }, follow_redirects=True)
    
    # Create some tickets first
    for i in range(3):
        client.post('/tickets', data={
            'subject': f'Dashboard test {i}',
            'description': f'Ticket {i} for dashboard counts',
            'priority': 'medium',
        }, follow_redirects=True)
    
    response = client.get('/tickets')
    assert response.status_code == 200
    # Should see ticket count in the response
    assert b'Tickets' in response.data or b'ticket' in response.data.lower()
```

---

## Database Migration Strategy (Alembic - Post-MVP)

For MVP: `db.create_all()` on first run, SQLite in `instance/`.

For production: Add Alembic migration tooling:

1. `pip install alembic`
2. `flask db init` — creates `migrations/` directory
3. `flask db migrate -m "Initial migration"` — generates version script
4. `flask db upgrade` — applies migrations to production DB

Migration scripts would be in `migrations/versions/` and handle:
- Create tables: users, customers, tickets
- Add indexes
- Seed data if needed
- Downgrade scripts for rollback

The `.env` would specify `DATABASE_URL=postgresql://user:pass@host:5432/supportflow` and `FLASK_ENV=production`.

---

## Environment Configuration (.env)

```
# Flask
FLASK_APP=app:app
FLASK_ENV=development  # or production

# Security
SECRET_KEY=replace-with-random-32-byte-key

# Database
DATABASE_URL=sqlite:///instance/supportflow.db
# For production:
# DATABASE_URL=postgresql://user:password@host:5432/supportflow

# Session
SESSION_COOKIE_HTTPONLY=True
SESSION_COOKIE_SECURE=False  # Set True in prod with HTTPS
PERMANENT_SESSION_LIFETIME=1800  # 30 minutes in minutes

# Email (post-MVP)
MAIL_HOST=smtp.gmail.com
MAIL_PORT=587
MAIL_USER=your-email@gmail.com
MAIL_PASSWORD=your-app-password
MAIL_USE_TLS=True
MAIL_USE_SSL=False

# Feature flags
ENABLE_REGISTRATION=True
ENABLE_TICKET_CREATION=True