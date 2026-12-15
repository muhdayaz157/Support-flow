# Non-Functional Requirements — SupportFlow

## NFR-01: Performance
- Page load time < 2 seconds for dashboard on typical broadband
- API response time < 500ms for ticket listing, ticket details, customer details
- Search returns results within 300ms even with 100+ tickets
- Database queries use appropriate indexes (see NFR-07)

## NFR-02: Security
- Passwords hashed using bcrypt (or Argon2) — never stored in plaintext
- Auth tokens stored in HTTP-only, secure cookies with SameSite=Lax
- Role-based access control prevents horizontal privilege escalation
- Input validation on all API endpoints prevents injection attacks
- SQL queries use parameterized queries/ORM — no raw SQL concatenation
- CSRF protection on all form submissions (Flask-WTF)
- Session timeout after 30 minutes of inactivity
- Password reset flow does not reveal whether email exists in system
- HTTPS enforced in production

## NFR-03: Responsive Design
- Application works on: desktop (1440px+), laptop (1024px), tablet (768px), mobile (375px)
- Sidebar collapses to hamburger menu on mobile below 640px
- All ticket CRUD functions accessible on mobile
- Tables scroll horizontally on narrow screens
- Touch-friendly target sizes (minimum 44px height, Tailwind `min-h-[44px]`)
- No horizontal scrolling on main content areas

## NFR-04: Accessibility (a11y)
- Color contrast ratio ≥ 4.5:1 for normal text, ≥ 3:1 for large text (WCAG AA)
- Keyboard navigation fully functional (Tab/Shift+Tab through all interactive elements)
- Focus visible on all interactive elements (Tailwind `outline-none ring-2 ring-primary`)
- Alt text on all informative images
- Form labels associated with inputs using `<label for="...">` 
- Error messages programmatically associated with form fields via `aria-describedby`
- Skip navigation link on page top (`#main-content`)
- `role="alert"` for validation error summaries
- Sufficient contrast for focus ring

## NFR-05: Browser Compatibility
- Chrome (latest): full support
- Firefox (latest): full support
- Safari (latest): full support
- Edge (latest): full support
- Graceful fallback for CSS features not supported in older browsers

## NFR-06: Maintainability
- Code organized into Flask blueprints: `auth`, `tickets`, `customers`, `errors`
- Each blueprint has: routes.py, models.py, templates/, tests/
- Consistent coding style (PEP 8 for Python, Tailwind conventions for CSS)
- Environment-based configuration using `.env` file and `python-dotenv`
- `app/` directory structure: `app/__init__.py`, `app/models/`, `app/routes/`, `app/templates/`, `app/static/`
- Separation of concerns — business logic not in routes/templates
- Clear separation: models (data), routes (request handling), templates (presentation)

## NFR-07: Scalability
- SQLite for local development / small deployments (single file, no server needed)
- PostgreSQL for production with SQLAlchemy connection pooling (`psycopg2` or `asyncpg`)
- Database indexes created on:
  - `tickets(status, priority, created_at)` — supports dashboard filtering and sorting
  - `tickets(assigned_to)` — supports agent workload queries
  - `tickets(customer_id)` — supports customer ticket history queries
  - `users(email)` — supports unique constraint and login lookups
  - `customers(email)` — supports unique constraint and customer lookup
- API designed with future extensibility in mind (resource-based URLs, consistent JSON structure)
- Code structure allows adding new features without refactoring existing working code
- Migration script included for SQLite → PostgreSQL transition

## NFR-08: Error Handling
- All unexpected errors return HTML error page (not raw Python stack trace to user)
- 404 page for missing routes/resources (both HTML and JSON API responses)
- 500 page for server errors (generic message, technical details logged)
- User-friendly error messages (never show passwords, SQL queries, or internal tracebacks)
- Logging of errors to stderr or log file for developer debugging (Python `logging` module)
- Graceful degradation — if one feature fails, others remain functional
- Form validation errors displayed inline next to relevant fields
- Validation error summary at top of form with list of issues

## NFR-09: Data Integrity
- Foreign key constraints between:
  - `tickets.assigned_to` → `users.id` (SET NULL on delete, cascade for assignment changes)
  - `tickets.customer_id` → `customers.id` (SET NULL on delete)
  - `customers.user_id` → `users.id` (if created by user, RESTRICT if tickets exist)
- `ticket.status` constrained to valid enum values: {new, open, in_progress, on_hold, resolved, closed}
- `ticket.priority` constrained to {low, medium, high}
- `users.role` constrained to {customer, agent, admin}
- `users.email` unique constraint enforced at database level
- `customers.email` unique constraint enforced at database level
- Cascade/delete rules documented and tested
- Database migrations handled via Alembic (or manual SQL for MVP)

## NFR-10: Deployment
- Single-file Flask application structure for simplicity (app.py or factory pattern)
- Environment variables via `.env` file:
  - `SECRET_KEY` — random 32-byte key for session signing
  - `DATABASE_URL` — SQLite path or PostgreSQL connection string
  - `DEBUG` — true/false for development/production
  - `MAIL_HOST`, `MAIL_PORT`, `MAIL_USER`, `MAIL_PASSWORD` — for email notifications (post-MVP)
- Production-ready with `gunicorn` + `waitress` (Windows) or `gunicorn` (Linux/macOS)
- Health check endpoint: `GET /healthz` returns `{status: "ok"}` with HTTP 200
- Static files served from `app/static/` in production
- Templates from `app/templates/`
- No debug mode in production (`DEBUG=False`)
- Favicon included from `app/static/img/`
- CSV export capability for ticket data (post-MVP, can use Python `csv` module)