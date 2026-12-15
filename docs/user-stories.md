# User Stories — SupportFlow

## Format: "As a [user role], I want [functionality], so that [benefit]."

### Authentication & Onboarding

**AU-1:** As a **new user**, I want to register for an account using my email and password, so that I can access the support system.
- **Acceptance:** Registration form validates email uniqueness, password minimum 8 characters; on success, I'm logged in and redirected to dashboard

**AU-2:** As a **registered user**, I want to log in to the application, so that I can access my tickets and workspace.
- **Acceptance:** Email/password form accepts correct credentials; on failure, error message displayed; I remain on login page to retry

**AU-3:** As a **logged-in user**, I want to log out, so that my session is securely ended.
- **Acceptance:** Logout invalidates my session/auth token; I'm redirected to login page; back button doesn't re-authenticate

### Ticket Management

**AT-1:** As a **logged-in agent or admin**, I want to create a new support ticket with a subject and description, so that I can log a customer issue.
- **Acceptance:** Ticket created with subject (min 5 chars), description (min 10 chars), priority (default medium); ticket appears on dashboard immediately; validation errors shown if fields too short

**AT-2:** As an **agent or admin**, I want to view all tickets on the dashboard with filtering and search, so that I can prioritize my work.
- **Acceptance:** Dashboard shows ticket count by status (New, Open, In Progress, On Hold, Resolved, Closed); filters by status/priority/assignee/customer work; search by subject/customer name returns results; pagination at 20 per page; empty state when no tickets match

**AT-3:** As an **agent or admin**, I want to view the details of a specific ticket, including all comments and history, so that I can understand the full context of the issue.
- **Acceptance:** Ticket details page shows subject, description, priority, status, customer info, assignee, creation and update timestamps; all comments displayed chronologically with author names; I can add a new comment; ticket history is complete

**AT-4:** As an **agent or admin**, I want to update a ticket's status through the workflow (New → Open → In Progress → On Hold → Resolved → Closed), so that I can track progress.
- **Acceptance:** Status dropdown shows only valid next transitions; invalid transition prevented with error message; ticket's updated_at timestamp updates; if moved to Resolved/Closed, optional resolution comment field

**AT-5:** As an **agent or admin**, I want to change a ticket's priority (low/medium/high), so that I can surface urgent issues.
- **Acceptance:** Priority can be changed via details page or dashboard quick-actions; dashboard re-sorts to surface high-priority tickets; visual badge shows priority color (red/orange/yellow/green)

**AT-6:** As an **admin**, I want to reassign a ticket to another agent, so that I can balance workload.
- **Acceptance:** Assignment dropdown shows all users with agent+ role; ticket reassigned; assignee notified (in-app); assignment timestamp recorded; I can see assignee on ticket page

**AT-7:** As a **customer (or anyone with ticket access)**, I want to search and filter tickets, so that I can find specific issues.
- **Acceptance:** Search bar filters tickets by subject containing my search text; filter by status works; filter by priority works; filter by assignee works; filter by customer works; combined filters use AND logic; reset button clears all

### Customer Management

**AC-1:** As an **agent or admin**, I want to create a new customer profile, so that I can track issue history per customer.
- **Acceptance:** Customer form validates name (required), email (required, unique); phone and company optional; duplicate email prevented with error; customer appears in ticket creation dropdown

**AC-2:** As an **agent or admin**, I want to view a customer's detailed profile with their ticket history, so that I have context before responding.
- **Acceptance:** Customer profile shows name, email, phone, company; ticket counts (total, open, resolved); list of their tickets (most recent first); clicking a ticket takes me to ticket details

### Role-Based Access Control

**AR-1:** As a **user**, I want the system to restrict what I can do based on my role, so that I can't access features or data outside my permissions.
- **Acceptance:** 
  - **Customer role:** Can create tickets, view only their own tickets, edit their profile
  - **Agent role:** Can create, view, edit, assign tickets (including others they're assigned to), add comments, change status of assigned tickets
  - **Admin role:** Full access — all tickets, all customers, all users, all settings
  - Unauthenticated users cannot access any protected routes
  - Role checked on every protected route and API endpoint; 403 shown if role insufficient

**AR-2:** As an **admin**, I want to ensure agents can only modify tickets assigned to them (or tickets they own), so that I can delegate work without chaos.
- **Acceptance:** Agent can change status/priority/add comments on tickets assigned to them; cannot change tickets assigned to other agents unless they're admin; attempt to modify another's ticket shows 403 error

### Dashboard & Analytics

**AD-1:** As an **agent or admin**, I want to see a dashboard overview of ticket volumes and status breakdown, so that I can understand the current support load.
- **Acceptance:** Dashboard shows: total tickets count, tickets by status (pie chart or bar), tickets by priority (color-coded badges), recent tickets (last 5-10), agent workload (if multi-agent)

**AD-2:** As an **admin**, I want to see analytics on team performance, so that I can identify bottlenecks and improve workflow.
- **Post-MVP:** Average resolution time per agent, tickets per agent, SLA compliance rate, common issue types, ticket volume over time (weekly/monthly chart)

### Notifications (Post-MVP)

**AN-1:** As an **agent**, I want to receive notifications when a ticket is assigned to me or when someone adds a comment, so that I know what action is needed.
- **Post-MVP:** In-app notifications + email notifications for assignment and comments

**AN-2:** As a **customer**, I want to be notified when my ticket status changes or when an agent adds a comment, so that I know the progress on my issue.
- **Post-MVP:** Email notifications for status changes and new comments; customers can opt-out in profile

### Profile & Settings

**AP-1:** As a **logged-in user**, I want to view and edit my profile, so that I can keep my information current.
- **Acceptance:** Profile page shows display name, email; can change password (current password verification); notification preferences (email vs in-app); profile picture (optional)

**AP-2:** As a **user**, I want a responsive application that works on my phone, so that I can support customers on the go.
- **Acceptance:** Application collapses sidebar to hamburger below 640px; all buttons and touch targets minimum 44px high; tables horizontal-scroll on mobile; font sizes scale appropriately; no layout breakage

---

## Epic Summary

| Epic | User Stories | Priority | MVP? |
|------|-------------|----------|------|
| Authentication | AU-1 to AU-3 | Critical | Yes |
| Ticket CRUD | AT-1 to AT-7 | Critical | Yes |
| Customer Management | AC-1 to AC-2 | High | Yes |
| Role-Based Access | AR-1 to AR-2 | Critical | Yes |
| Dashboard & Analytics | AD-1 to AD-2 | High | Yes (AD-1 only) |
| Notifications | AN-1 to AN-2 | Low | No (post-MVP) |
| Profile & Settings | AP-1 to AP-2 | Medium | Yes (basic) |

## Traceability Matrix

```
Requirements → User Stories → Implementation Tasks → Tests

FR-01 (Register) → AU-1 → Task T-01 → test_auth_register.py → PASS
FR-02 (Login) → AU-2 → Task T-02 → test_auth_login.py → PASS
FR-03 (Logout) → AU-3 → Task T-03 → test_auth_logout.py → PASS
FR-04 (Create Ticket) → AT-1 → Task T-04 → test_ticket_create.py → PASS
FR-05 (Ticket List) → AT-2 → Task T-05 → test_ticket_list.py → PASS
FR-06 (Ticket Details) → AT-3 → Task T-06 → test_ticket_detail.py → PASS
FR-07 (Status Update) → AT-4 → Task T-07 → test_ticket_status.py → PASS
FR-08 (Priority Update) → AT-5 → Task T-08 → test_ticket_priority.py → PASS
FR-09 (Create Customer) → AC-1 → Task T-09 → test_customer_create.py → PASS
FR-10 (Customer Details) → AC-2 → Task T-10 → test_customer_detail.py → PASS
FR-11 (Ticket Assignment) → AT-6 → Task T-11 → test_ticket_assign.py → PASS
FR-12 (Search/Filter) → AT-7 → Task T-12 → test_ticket_search.py → PASS
FR-13 (RBAC) → AR-1 → Task T-13 → test_rbac.py → PASS
AD-01 (Dashboard) → AD-1 → Task T-14 → test_dashboard.py → PASS