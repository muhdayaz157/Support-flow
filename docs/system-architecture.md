# System Architecture — SupportFlow

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    CLIENT / WEB BROWSER                         │
│                                                                 │
│  ── HTML5 + Tailwind CSS (CDN or built assets)                 │
│  ── HTMX for interactivity (ajax, partial updates)             │
│  ── JavaScript: vanilla for small enhancements                 │
│  ── Responsive design: mobile-first, collapse sidebar < 640px  │
│  ── Accessibility: ARIA, focus rings, color contrast           │
└─────────────────────────────────────────────────────────────────┘
                                   │
                                   ▼
┌─────────────────────────────────────────────────────────────────┐
│                    FLASK BACKEND APPLICATION                     │
│  (Python 3.12, SQLAlchemy ORM, Flask, Flask-Login, Flask-WTF) │
│                                                                 │
│  ── app/__init__.py        — Application factory                 │
│  │                           Creates app, registers blueprints,     │
│  │                           configures extensions,             │
│  │                           registers error handlers           │
│  ▼                                                                 │
│  ── app/auth/              — Authentication blueprint             │
│  │   routes.py              — /auth/register, /auth/login,       │
│  │   models.py               — User model (id, email,           │
│  │                       password_hash, display_name,          │
│  │                       role, registered_at, last_login)       │
│  │   forms.py                — Registration & Login forms        │
│  ▼                                                                 │
│  ── app/tickets/           — Tickets blueprint                  │
│  │   routes.py              — CRUD routes, status/priority       │
│  │                       assignment, search, filtering         │
│  │   models.py               — Ticket model (id, subject,       │
│  │                       description, priority, status,        │
│  │                       customer_id, assigned_to,             │
│  │                       created_at, updated_at,               │
│  │                       __valid_transitions__)                │
│  │   forms.py                — Ticket creation/edit forms        │
│  │   templates/              — ticket list, detail, create,    │
│  │                       edit, assign                         │
│  ▼                                                                 │
│  ── app/customers/         — Customers blueprint                │
│  │   routes.py              — CRUD routes                         │
│  │   models.py               — Customer model (id, name,       │
│  │                       email, phone, company,              │
│  │                       created_at, user_id)                 │
│  ▼                                                                 │
│  ── app/partials/          — Reusable template partials          │
│  │   ── sidebar.html         — Premium dark navy sidebar        │
│  │   ── topbar.html          — Top navigation bar              │
│  │   ── flash-messages.html — Bootstrap-flash-style messages   │
│  │   ── navbar.html          — Mobile hamburger menu          │
│  ▼                                                                 │
│  ── app/errors/            — Error handlers                      │
│  │   — 404, 403, 500 HTML pages                                 │
│  ▼                                                                 │
│  ── app/static/            — CSS, JS, images                     │
│  │   ── css/                 — Tailwind directives, custom CSS   │
│  │   ── js/                  — HTMX config, small vanilla JS    │
│  │   └── img/                — Favicon, icons                 │
│  ▼                                                                 │
│  ── instance/              — SQLite database (dev) /             │
│       │                       PostgreSQL production db             │
│  ▼                                                                 │
│  ── tests/                 — Pytest test suite                   │
│       │                       test_auth.py, test_tickets.py,      │
│       │                       test_customers.py, test_rbac.py      │
│  ▼                                                                 │
│  ── .env                   — Environment variables:               │
│       SECRET_KEY, DATABASE_URL, DEBUG                          │
└─────────────────────────────────────────────────────────────────┘
                                   │
                                   ▼
┌─────────────────────────────────────────────────────────────────┐
│                    DATABASE (SQLite / PostgreSQL)                │
│                                                                 │
│  Tables:                                                          │
│                                                                 │
│  ── users                                                    │
│    id (PK), email (UNIQUE), password_hash,                     │
│    display_name, role (customer/agent/admin),                 │
│    registered_at, last_login, last_seen                       │
│                                                                 │
│  ── customers                                                │
│    id (PK), name, email (UNIQUE),                            │
│    phone, company, user_id (FK → users),                     │
│    created_at, last_activity_at                               │
│                                                                 │
│  ── tickets                                                  │
│    id (PK), subject,                                         │
│    description,                                              │
│    priority (low/medium/high),                               │
│    status (new/open/in_progress/on_hold/resolved/closed),    │
│    customer_id (FK → customers, SET NULL on delete),         │
│    assigned_to (FK → users, SET NULL on delete),             │
│    created_at, updated_at,                                   │
│    __valid_transitions__ (JSON or enum)                       │
│                                                                 │
│  Indexes:                                                        │
│    tickets(status, priority, created_at)                       │
│    tickets(assigned_to)                                        │
│    tickets(customer_id)                                        │
│    users(email)                                                │
│    customers(email)                                            │
└─────────────────────────────────────────────────────────────────┘
```

## Component Diagram

```
┌───────────────────┐       ┌────────────────────┐
│     Web Browser   │       │   Flask Application │
│  (HTML/CSS/JS)    │◀────▶│  (Python 3.12)     │
└───────────────────┘       └────────────────────┘
           │                   │
           │ POST/GET          │
           │ (HTMX/ajax)       │
           ▼                   ▼
┌───────────────────────┐  ┌─────────────────────┐
│     HTTP Requests     │  │   Flask Blueprints  │
│  ── GET /             │  │  ── auth           │
│  ── GET /dashboard    │  │  ── tickets        │
│  ── GET /tickets/1    │  │  ── customers      │
│  ── POST /tickets     │  │  ── errors         │
│  ── PATCH /tickets/1  │  └─────────────────────┘
│  ── GET /healthz      │           │
└───────────────────────┘           │
                                    ▼
                              ┌─────────────────┐
                              │   SQLAlchemy ORM │
                              │   (Models + Migrations) │
                              └─────────────────┘
                                        │
                                        ▼
                              ┌───────────────────────┐
                              │   SQLite / PostgreSQL │
                              │   (instance/ supportflow.db) │
                              └───────────────────────┘
```

## Technology Stack

| Layer | Technology | Rationale |
|-------|-----------|-----------|
| **Backend** | Flask (Python 3.12) | Lightweight, easy to learn, Python ecosystem, good for SaaS apps; built-in session management; extensible with blueprints |
| **ORM** | SQLAlchemy | Pythonic ORM, supports both SQLite (dev) and PostgreSQL (prod), migrations via Alembic |
| **Authentication** | Flask-Login + custom user model | Session-based auth (not JWT for simplicity); user loader pattern; role checking; well-established pattern |
| **Forms** | Flask-WTF + WTForms | CSRF protection built-in, validation helpers, integrates with Flask | 
| **CSS** | Tailwind CSS (via CDN or build) | Utility-first, highly customizable, small production CSS, responsive by default, dark mode support |
| **Interactivity** | HTMX | AJAX without writing JavaScript, partial updates, works well with Flask/Tailwind, lightweight |
| **Database** | SQLite (dev) / PostgreSQL (prod) | Zero-config dev setup; enterprise production readiness; same ORM, different URI |
| **Testing** | Pytest | Python-standard testing, fixtures, easy to read; works with Flask test client |
| **Deployment** | Gunicorn + Waitress/uWSGI | Production WSGI server; gunicorn (Linux/macOS), waitress (Windows) |
| **Environment** | python-dotenv + .env files | Simple config separation; no need for complex deployment pipelines for MVP |

## API Design

### Base URL Structure
All API endpoints follow REST conventions:
- `GET /` — redirect to dashboard (or health check)
- `GET /auth/login` — login form
- `POST /auth/login` — authenticate
- `GET /auth/register` — register form
- `POST /auth/register` — create account
- `GET /auth/logout` — logout
- `GET /tickets` — list tickets (with filters)
- `POST /tickets` — create ticket
- `GET /tickets/<id>` — ticket details
- `PATCH /tickets/<id>/status` — update status
- `PATCH /tickets/<id>/priority` — update priority
- `PATCH /tickets/<id>/assign` — reassign ticket
- `GET /customers` — list customers
- `POST /customers` — create customer
- `GET /customers/<id>` — customer details
- `GET /healthz` — health check

### Response Formats

**HTML Responses (for browser navigation):**
- Successful operations redirect to appropriate page with flash message
- Form errors re-render form with error messages
- 404/500 render error HTML pages

**JSON Responses (for HTMX partial updates or future API):**
- `{"success": true, "message": "Ticket created"}` 
- `{"success": false, "errors": {"field": ["error msg"]}}`
- `{"ticket": {...}}` — full ticket object
- `{"customers": [...]}` — customer list

### Error Status Codes
- `200` — success (GET, PATCH)
- `201` — created (POST)
- `302` — redirect (after form submission)
- `400` — validation error
- `401` — unauthenticated (no/invalid token)
- `403` — authorized but wrong role
- `404` — not found
- `500` — server error

## Error-Handling Strategy

### 1. HTTP Error Codes
| Code | When | Response |
|------|------|----------|
| 401 | No valid auth token | Redirect to login with `?next=` or JSON `{"error": "unauthorized"}` |
| 403 | Valid auth but insufficient role | JSON `{"error": "forbidden"}` or HTML 403 page |
| 404 | Route or resource not found | HTML 404 page; JSON `{"error": "not_found"}` |
| 400 | Validation/validation failure | JSON `{"errors": {...}}` or form with error messages |
| 500 | Unexpected server error | HTML 500 page; log full traceback to stderr; user sees generic error |

### 2. Error Pages (HTML)
- **404 Page:** "Page Not Found" — links back to dashboard/home
- **403 Page:** "Access Forbidden" — explains role limitation, links to dashboard
- **500 Page:** "Something went wrong" — generic message, don't show traceback to user

### 3. Logging
- All unhandled exceptions logged via Python `logging` module
- Log format: `[%(asctime)s] %(levelname)s in %(module)s: %(message)s`
- Log to stderr (captured by gunicorn/waitress in production)
- Structured enough to correlate with requests (include request path, user_id if available)

### 4. Input Validation
- **Server-side:** WTForms validation on all forms; SQLAlchemy model validation; never trust client input
- **Client-side:** HTML5 required, min/max, pattern attributes; Tailwind for visual feedback; HTMX confirms before destructive actions
- **Never** rely on client-side validation alone — always server-side

### 5. Database Error Handling
- Integrity errors (unique constraint violations) caught and converted to user-friendly messages
- Foreign key violations — user sees "related data error" not raw SQL error
- Connection errors — graceful degradation or meaningful message; never crash with raw DB error

### 6. CSRF Protection
- All form submissions include CSRF token (Flask-WTF `csrf_token` in templates)
- JSON/AJAX requests: CSRF token in `X-CSRFToken` header (HTMX automatically includes if using same-origin)
- Token stored in cookie and accessed via JavaScript `document.cookie`

### 7. Session Management
- Flask-Login handles session tracking
- Session cookie: `flask_session` (signed, HTTP-only in production)
- Lifetime: 30 minutes of inactivity (configurable via `PERMANENT_SESSION_LIFETIME`)
- Regenerate session on login to prevent session fixation

### 8. Error Handler Decorator (pattern)
```python
def handle_errors(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        try:
            return f(*args, **kwargs)
        except ValidationError as e:
            return jsonify({"errors": e.messages}), 400
        except Exception as e:
            logging.error(f"Unexpected error in {f.__name__}: {e}", exc_info=True)
            return jsonify({"error": "Internal server error"}), 500
    return wrapper
```

## Security Considerations

### Authentication Security
- Passwords hashed with `werkzeug.security.generate_password_hash()` (uses PBKDF2 by default, upgradeable to Argon2)
- Password verification with `check_password_hash()`
- Constant-time comparison to prevent timing attacks
- Auth tokens in HTTP-only cookies — not accessible via JavaScript
- SameSite=Lax prevents CSRF via cross-site; Strict would break logout links
- Session regenerated on login (`login_user(user, fresh=True)`)

### Authorization Security
- Role check on every protected route: `@login_required` + `@role_required('admin')`
- Resource ownership check: ticket's `assigned_to` or `customer_id` verified against current user
- Horizontal privilege escalation prevented — user can only access their own resources or those they're assigned to
- Admins can access everything; agents can access assigned tickets + their own; customers can access their tickets only

### Input Sanitization
- WTForms handles XSS escaping in templates (Jinja2 `{{ ... }}` auto-escapes)
- No raw SQL — all queries via SQLAlchemy ORM with parameterized queries
- Form fields have validators (DataRequired, Length, Email, etc.)
- User input displayed with `{{ ticket.subject }}` — auto-escaped

### HTTPS & Network
- `SESSION_COOKIE_SECURE=True` in production (HTTPS only)
- `ENV=production` disables debug toolbar, error details
- `Talisman` or manual headers for HSTS, CSP, X-Frame-Options (post-MVP)
- Development: HTTP allowed; production: HTTPS enforced

### Dependency Security
- `requirements.txt` with pinned versions for reproducibility
- Regular `pip install --upgrade` schedule (monthly check)
- `pip-audit` or `safety check` for known vulnerabilities
- No bleeding-edge packages for MVP stability

## Deployment Architecture

### Development Environment
```
localhost:5000  (or .5000 / .8000)
Flask debug mode: on
Database: SQLite (instance/supportflow.db)
Config: .env with DEBUG=True
```

### Production Environment
```
gunicorn --bind 0.0.0.0:8000 --workers 4 app:app
or
waitress-serve --host 0.0.0.0 --port 8000 app:app
```

```
Domain: supportflow.example.com (HTTPS via Let's Encrypt)
Database: PostgreSQL (external or hosted (Supabase, ElephantSQL, etc.))
Config: .env with DEBUG=False, SESSION_COOKIE_SECURE=True
Web server: nginx or Apache as reverse proxy → gunicorn/waitress
```

### Environment Variables (.env)
```
FLASK_APP=app:app
FLASK_ENV=production
SECRET_KEY=random-32-byte-key-here
DATABASE_URL=postgresql://user:pass@host:5432/supportflow
DEBUG=False
SESSION_COOKIE_SECURE=True
SESSION_COOKIE_HTTPONLY=True
# Email (post-MVP)
MAIL_HOST=smtp.gmail.com
MAIL_PORT=587
MAIL_USER=your-email@gmail.com
MAIL_PASSWORD=your-app-password
```

### Database Migration Strategy
- **MVP:** SQLite in `instance/` directory — zero setup, file is backed up with git
- **Production migration:** Provide SQL migration script to move from SQLite to PostgreSQL
- **Alembic** (optional for MVP; can add later if needed)
- Manual migration script provided in `docs/`:
  1. Export SQLite data to CSV/JSON
  2. Create PostgreSQL database
  3. Import data
  4. Update `DATABASE_URL` in `.env`
  5. Verify all tables, indexes, constraints present

### Scaling Considerations (Post-MVP)
- PostgreSQL connection pooling with `psycopg2.pool` or SQLAlchemy `queue`
- Read replicas for analytics queries (dashboard charts)
- Cache ticket lists with Redis (if dashboard becomes slow at scale)
- Rate limiting on API endpoints (post-MVP)
- CDN for static assets (Tailwind CSS, images)