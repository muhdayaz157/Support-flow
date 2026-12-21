# SupportFlow — Customer Support Management Platform

A production-ready SaaS support platform built with **Flask + SQLAlchemy** (SQLite for dev, PostgreSQL-ready for production), **Jinja2 + Tailwind CSS + HTMX**, and **Flask-Login** role-based auth. Built spec-first (Spec-Driven Development) — discovery → requirements → architecture → design system → implementation → tests.

## Features

- **Role-based access** — Admin (full), Agent (manage tickets), Customer (own tickets only)
- **Secure auth** — hashed passwords, session cookies, CSRF on all forms
- **Ticket workflow** — `new → open → in_progress → on_hold → resolved → closed` with validated transitions
- **Ticket CRUD + priority** (low/medium/high), assignment (admin reassigns), comments/conversation
- **Customer management** — profiles with ticket history & counts, inline creation from ticket form
- **Dashboard** — stats cards, status breakdown, search + filters (status/priority/assignee/customer), pagination
- **Analytics** — 30-day volume chart, status/priority breakdown, agent workload, avg. resolution time
- **Profile & settings** — edit details, change password
- **Responsive, accessible UI** — dark/light (`prefers-color-scheme`), collapsible sidebar, keyboard focus rings

## Quick start

```bash
pip install -r requirements.txt
cp .env.example .env        # set SECRET_KEY (Windows: copy .env.example .env)
python seed.py              # creates DB + demo users/tickets (idempotent)
python run.py               # http://127.0.0.1:5000
```

### Demo accounts (from `seed.py`)

| Role | Email | Password |
|---|---|---|
| Admin | `admin@example.com` | `admin1234` |
| Agent | `agent@example.com` | `agent1234` |
| Customer | `customer@example.com` | `customer1234` |

> Note: use `@example.com` (not `@supportflow.local`) — WTForms' email validator rejects `.local` domains, which would make login fail.

> Change these before any real deployment.

## Project structure

```
app/
  __init__.py        app factory + extensions (db, login_manager)
  models.py          User, Customer, Ticket, Comment
  utils.py           RBAC decorators, ticket filtering
  auth/              login / register / logout / profile
  dashboard/         home dashboard + analytics
  tickets/           ticket CRUD, status/priority, assignment, comments
  customers/         customer CRUD
  templates/         Jinja2 (base.html + per-feature folders)
  static/            css / js / img
run.py               entry point
seed.py              demo data
tests/               pytest suite
docs/                SDD specs (product, requirements, architecture, design…)
```

## Configuration (`.env`)

| Variable | Default | Notes |
|---|---|---|
| `SECRET_KEY` | dev fallback | Set a long random value in production |
| `FLASK_ENV` | unset (dev) | `production` enables secure cookies |
| `DATABASE_URL` | `sqlite:///supportflow.db` | Resolves to `instance/supportflow.db`; use PostgreSQL URL in prod |

## Tests

```bash
pytest tests/ -v
```

## Production notes

- Run behind a WSGI server (`gunicorn` on Linux, `waitress` on Windows) + reverse proxy with HTTPS.
- Set `FLASK_ENV=production` and a strong `SECRET_KEY`.
- Migrate SQLite → PostgreSQL by changing `DATABASE_URL` (SQLAlchemy models are DB-agnostic).

Built with Spec-Driven Development — see `docs/` for product overview, requirements, architecture, and design system.
