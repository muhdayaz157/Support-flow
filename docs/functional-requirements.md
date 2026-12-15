# Functional Requirements — SupportFlow

## FR-01: User Registration
**Description:** New users can create an account using email and password.
**User Requirements:** 
- User provides email, password, and display name during registration
- Email must be unique across the system
- Password minimum 8 characters
**Expected Behavior:**
- On successful registration, user is automatically logged in
- On duplicate email, user sees error message and cannot register
- Password strength validated on form submit
**Input:** 
- `POST /auth/register` — {email, password, display_name}
**Output:** 
- `200` — {user_id, email, display_name, role, auth_token}
- `400` — {error: "Email already registered" / "Password too weak" / validation errors}

## FR-02: User Login
**Description:** Registered users can authenticate to receive an auth token.
**User Requirements:** 
- User provides email and password
- Remember me option (optional for MVP)
**Expected Behavior:**
- On correct credentials, user receives auth token and is redirected to dashboard
- On incorrect credentials, user sees error message and can retry
- Login attempt counted for security monitoring
**Input:** 
- `POST /auth/login` — {email, password}
**Output:** 
- `200` — {user_id, email, display_name, role, auth_token}
- `401` — {error: "Invalid email or password"}

## FR-03: User Logout
**Description:** Authenticated users can end their session.
**User Requirements:** 
- Requires valid auth token
**Expected Behavior:**
- Token invalidated/session destroyed
- User redirected to login page
- Protected routes redirect to login

## FR-04: Ticket Creation
**Description:** Authenticated users with appropriate role can create a new support ticket.
**User Requirements:** 
- Ticket has: subject (required), description (required), priority (low/medium/high, default medium), customer_id (optional), status (defaults to "new"), assigned_to (optional, agent/admin only)
- Can associate ticket with existing customer or create new customer
**Expected Behavior:**
- Form validation: subject min 5 chars, description min 10 chars
- Ticket appears on dashboard immediately for assigned agent and admins
- Creator sees ticket on their view based on role
- If customer_id provided, ticket linked to that customer's history
**Input:** 
- `POST /tickets` — {subject, description, priority?, customer_id?, status?}
**Output:** 
- `201` — {ticket_id, subject, priority, status, customer_id, assigned_to, created_at}
- `400` — {error: validation messages}
- `401` / `403` — authentication/authorization error

## FR-05: Ticket Listing (Dashboard)
**Description:** Authenticated users can view a list of tickets with filtering and pagination.
**User Requirements:** 
- Filter by: status (new/open/in_progress/on_hold/resolved/closed), priority (low/medium/high), assignee, customer
- Search by ticket subject or customer name
- Pagination: 20 tickets per page
- Role-based visibility: customers see their own tickets; agents see assigned + their own; admins see all
**Expected Behavior:**
- Dashboard shows ticket count by status at-a-glance
- Tickets sorted by creation date (newest first) or priority (high first)
- Empty state when no tickets match filters
- Pagination controls work across multiple pages
**Input:** 
- `GET /tickets?status=&priority=&assignee=&customer=&search=&page=`
**Output:** 
- `200` — {tickets: [{id, subject, priority, status, assignee_name, customer_name, created_at}], pagination: {page, per_page, total, total_pages}}
- `401` / `403` — auth/authorization error

## FR-06: Ticket Details
**Description:** View complete ticket information including all comments and history.
**User Requirements:** 
- Ticket ID required
- Shows: subject, description, priority, status, customer info, assignee, creation time, last update time, all comments with author, timestamps, and text
**Expected Behavior:**
- Comments displayed in chronological order (oldest first)
- Can add new comment (authenticated users with appropriate role)
- Comment author displayed with each comment
- Ticket status can be updated from details page (admin/agent)
**Input:** 
- `GET /tickets/{id}` — returns ticket object
- `POST /tickets/{id}/comments` — {text}
**Output:** 
- `200` — {ticket: {id, subject, description, priority, status, customer: {id, name, email}, assignee: {id, name, email}, comments: [{id, text, author_name, created_at}], created_at, updated_at}}
- `404` — {error: "Ticket not found"}
- `401` / `403` — auth/authorization error

## FR-07: Ticket Status Update
**Description:** Change ticket status through the workflow.
**User Requirements:** 
- Valid transitions: New → Open → In Progress → On Hold → Resolved → Closed
- Some transitions may require justification (optional for MVP)
- Status change notifies assigned agent and/or customer (optional — email post-MVP)
**Expected Behavior:**
- Status dropdown shows valid next states
- Invalid transition prevented with error message
- Ticket's `updated_at` timestamp updates
- If ticket moved to Resolved/Closed, can optionally set resolution comment
**Input:** 
- `PATCH /tickets/{id}/status` — {status}
**Output:** 
- `200` — {ticket: {id, status, updated_at}}
- `400` — {error: "Invalid status transition"}
- `401` / `403` — auth/authorization error

## FR-08: Ticket Priority Update
**Description:** Change ticket priority level.
**User Requirements:** 
- Priority levels: low, medium, high
- High-priority tickets surface prominently on dashboard
**Expected Behavior:**
- Priority can be changed via ticket details page or dashboard quick-actions
- Dashboard re-sorts when priority changes
- Visual indicator (color badge) shows priority level
**Input:** 
- `PATCH /tickets/{id}/priority` — {priority}
**Output:** 
- `200` — {ticket: {id, priority, updated_at}}
- `400` — {error: "Invalid priority value"}
- `401` / `403` — auth/authorization error

## FR-09: Customer Creation
**Description:** Create a new customer profile.
**User Requirements:** 
- Customer has: name (required), email (required, unique), phone (optional), company (optional)
- Email must be unique across all customers
- Can be created independently or when creating a ticket
**Expected Behavior:**
- Form validates all fields
- Duplicate email prevents creation with error message
- Customer appears in customer selection lists
**Input:** 
- `POST /customers` — {name, email, phone?, company?}
**Output:** 
- `201` — {customer_id, name, email, phone, company, created_at}
- `400` — {error: validation messages / "Email already exists"}
- `401` / `403` — auth/authorization error

## FR-10: Customer Details
**Description:** View customer profile with their ticket history.
**User Requirements:** 
- Customer ID required
- Shows: name, email, phone, company, total tickets, open tickets, resolved tickets, last activity
- Lists all tickets associated with this customer, most recent first
**Expected Behavior:**
- Ticket count displayed prominently
- Tickets can be filtered by status
- Clicking a ticket takes you to ticket details
**Input:** 
- `GET /customers/{id}` — returns customer object
**Output:** 
- `200` — {customer: {id, name, email, phone, company, ticket_counts: {total, open, resolved}, tickets: [{id, subject, priority, status, assignee, created_at}]}}
- `404` — {error: "Customer not found"}
- `401` / `403` — auth/authorization error

## FR-11: Ticket Assignment
**Description:** Reassign a ticket to a different agent.
**User Requirements:** 
- Only admins and ticket creators (if they have agent role) can reassign
- Assignee must have agent or admin role
- Assignee is notified of new assignment (optional — email post-MVP)
**Expected Behavior:**
- Assignment dropdown shows all users with agent+ role
- Ticket's assigned_to field updated
- Assignment timestamp recorded
- New assignee sees ticket on their dashboard
**Input:** 
- `PATCH /tickets/{id}/assign` — {assignee_user_id}
**Output:** 
- `200` — {ticket: {id, assigned_to: {id, name, email}, assigned_at}}
- `400` — {error: "Cannot assign to self / User is not an agent / Ticket already assigned to this user"}
- `401` / `403` — auth/authorization error

## FR-12: Search and Filtering
**Description:** Search tickets and apply filters on the dashboard and ticket listing.
**User Requirements:** 
- Search by: ticket subject contains text, customer name contains text
- Filter by: status, priority, assignee, customer
- Combined filters work (AND logic)
- Case-insensitive search
**Expected Behavior:**
- Search returns tickets matching any of the search terms in subject or customer name
- Filters narrow down the displayed set
- Reset filters button clears all filters
- No results state displayed when filters match nothing
**Input:** 
- `GET /tickets` with query parameters as in FR-05
**Output:** 
- `200` — filtered/paginated ticket list as in FR-05
- `401` / `403` — auth/authorization error

## FR-13: Role-Based Access Control
**Description:** Different users have different capabilities based on their role.
**User Requirements:** 
- Three roles: customer, agent, admin
- Customers: can create tickets, view their own tickets, view/edit their profile
- Agents: can create, view, edit, and assign tickets (including others' tickets they're assigned to); can add comments; can change status of tickets they're assigned to
- Admins: full access — all tickets, all customers, all users, all settings
**Expected Behavior:**
- Unauthenticated users cannot access any protected routes
- Users cannot perform actions outside their role via URL manipulation
- Role checked on every protected route and API endpoint
**Output:** 
- `401` — no auth token / invalid token
- `403` — auth valid but role insufficient for action

---

# Non-Functional Requirements — SupportFlow

## NFR-01: Performance
- Page load time < 2 seconds for dashboard on typical broadband
- API response time < 500ms for ticket listing, ticket details, customer details
- Search returns results within 300ms even with 100+ tickets

## NFR-02: Security
- Passwords hashed using bcrypt (or Argon2) — never stored in plaintext
- Auth tokens are HTTP-only, secure, SameSite=Lax cookies (or JWT with proper validation)
- Role-based access control prevents horizontal privilege escalation
- Input validation on all API endpoints prevents injection attacks
- SQL queries use parameterized queries/ORM — no raw SQL concatenation
- CSRF protection on all form submissions
- Session timeout after 30 minutes of inactivity
- Password reset flow does not reveal whether email exists in system

## NFR-03: Responsive Design
- Application works on: desktop (1440px+), laptop (1024px), tablet (768px), mobile (375px)
- Sidebar collapses to hamburger menu on mobile
- All ticket CRUD functions accessible on mobile
- Tables scroll horizontally on narrow screens
- Touch-friendly target sizes (minimum 44px height)

## NFR-04: Accessibility (a11y)
- Color contrast ratio ≥ 4.5:1 for normal text, ≥ 3:1 for large text
- Keyboard navigation fully functional (Tab/Shift+Tab through all interactive elements)
- Focus visible on all interactive elements
- Alt text on all informative images
- Form labels associated with inputs
- Error messages programmatically associated with form fields
- Skip navigation link on page top

## NFR-05: Browser Compatibility
- Chrome (latest): full support
- Firefox (latest): full support
- Safari (latest): full support
- Edge (latest): full support

## NFR-06: Maintainability
- Code organized into modules/blueprints: auth, tickets, customers, errors
- Each blueprint has: routes, models, templates, tests
- Consistent coding style (PEP 8 for Python, Tailwind conventions for CSS)
- Environment-based configuration (development vs production)
- Clear separation of concerns — business logic not in routes/templates

## NFR-07: Scalability
- SQLite for local development / small deployments
- PostgreSQL for production with connection pooling
- Database indexes on: tickets(status, priority, created_at), tickets(assigned_to), tickets(customer_id), users(email)
- API designed for future enhancements (versioning not needed for MVP but structure supports it)
- Code structure allows adding new features without refactoring existing working code

## NFR-08: Error Handling
- All unexpected errors return HTML error page (not raw JSON stack trace)
- 404 page for missing routes/resources
- 500 page for server errors
- User-friendly error messages (not technical debug info)
- Logging of errors to console/file for developer debugging
- Graceful degradation — if one feature fails, others remain functional

## NFR-09: Data Integrity
- Foreign key constraints between tickets and users, tickets and customers
- Ticket.status constrained to valid enum values
- Ticket.priority constrained to {low, medium, high}
- User.role constrained to {customer, agent, admin}
- Cascade deletes: deleting a user sets assigned_to NULL on their tickets (or restricts if tickets exist)
- Deleting a customer sets customer_id NULL on their tickets (or restricts)

## NFR-10: Deployment
- Single-file Flask application structure for simplicity
- Environment variables for: SECRET_KEY, DATABASE_URL, DEBUG, MAIL_SETTINGS
- Production-ready with gunicorn + waitress/uWSGI
- Migration script from SQLite to PostgreSQL provided
- Health check endpoint: GET /healthz returns {status: "ok"}