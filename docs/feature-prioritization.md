# Feature Prioritization

## MVP Feature Set (Phase 1 — Core Functionality)

These features must be delivered for a functional MVP:

| Feature | Description | Priority | Acceptance Criteria |
|---------|-------------|----------|---------------------|
| **User Registration & Login** | Secure sign-up/login with email + password; role assignment (customer/agent/admin) | Critical | New users can register; existing users login; password reset flow works; roles are enforced |
| **Ticket Creation** | Create tickets with subject, description, priority (low/medium/high), and optional customer association | Critical | Form validates all fields; ticket appears on dashboard immediately; priority affects sort order |
| **Ticket Listing / Dashboard** | View all tickets with status/priority filters, search, and pagination | Critical | Dashboard shows ticket count breakdown; filters by status/priority work; search finds tickets by subject; pagination works |
| **Ticket Details & Comments** | View individual ticket with full history of comments and status changes | Critical | All comments visible in chronological order; can add new comment; comment timestamps displayed |
| **Ticket Status Management** | Progress tickets through: New → Open → In Progress → On Hold → Resolved → Closed | Critical | Status transitions are valid; status updates notify the assigned agent; visible on ticket page |
| **Ticket Priority Management** | Assign and visualize priority levels (low/medium/high) | Critical | Priority displayed on dashboard list; high-priority tickets sorted to top; can be changed via UI |
| **Customer Management** | Create/view customers with name, email, and issue history | High | Customer can be selected when creating ticket; profile shows their open/resolved ticket count; email is unique |
| **Ticket Assignment** | Assign tickets to specific agents | High | Only admins and the ticket assigner can reassign; assignee notified of assignment; visible on ticket and dashboard |
| **Search & Filtering** | Search tickets by subject, filter by status, priority, assignee, customer | High | Search returns relevant results; filter by status works; filter by priority works; filter by assignee works; filter by customer works |

## Post-MVP Features (Phase 2 — Enhanced Functionality)

These are valuable but can be delivered after initial launch:

| Feature | Description |
|---------|-------------|
| **Email Notifications** | Email sent to agents on ticket assignment/comment; email sent to customers on status changes |
| **Ticket SLA Tracking** | Automatic SLA deadline calculation based on priority; overdue tickets flagged |
| **User Profile Management** | Users can update their password, profile picture, notification preferences |
| **Role-Based Access Control** | Fine-grained permissions: what each role can create, view, edit, delete |
| **Dashboard Analytics** | Charts: ticket volume over time, resolution time, tickets per agent, SLA compliance rate |
| **Export Reports** | CSV export of ticket data for external analysis |
| **Mobile Responsiveness** | Full functionality on mobile devices (already core design goal) |
| **Dark/Light Theme** | Support for both color schemes with CSS prefers-color-scheme |

## Feature Cutting Order (if needed)

If we need to reduce scope to meet a deadline, cut in this order (least impact first):

1. **Export Reports** — Data can still be viewed in UI; not critical for day-to-day ops
2. **SLA Tracking** — Manual priority flagging still works; SLA is enhancement
3. **Email Notifications** — In-app notifications sufficient for initial MVP; email is convenience
4. **Role-Based Access Control Granularity** — Start with 3 roles (customer/agent/admin); can add permissions later
5. **Dashboard Analytics Charts** — Basic counts and status breakdown sufficient; charts are visual enhancement
6. **User Profile Management** — Basic profile created at registration; advanced edits can wait
7. **Mobile Responsiveness Testing** — Design is responsive; minor tweaks can be iterated

## Priority Rationale

- **Critical (must-have for launch):** User auth, ticket CRUD, basic dashboard — these deliver the core value proposition of "organize and track support tickets"
- **High (essential for useful MVP):** Assignment, customer search, filtering — these make the system usable for daily work
- **Post-MVP (enhance post-launch):** Email, SLA, analytics charts, exports — these improve the experience but don't block the core workflow

## Traceability Matrix (high-level)

```
Requirements → Specifications → MVP Features → Implementation Tasks → Tests

User registration/login → functional-requirements.md → Task T-01 → test-auth.py → PASS
Ticket creation → functional-requirements.md → Task T-02 → test-tickets.py → PASS
Ticket dashboard → functional-requirements.md → Task T-03 → test-dashboard.py → PASS
Ticket details/comments → functional-requirements.md → Task T-04 → test-comments.py → PASS
Ticket status → functional-requirements.md → Task T-05 → test-workflow.py → PASS
Customer management → functional-requirements.md → Task T-06 → test-customers.py → PASS
Ticket assignment → functional-requirements.md → Task T-07 → test-assignment.py → PASS
Search/filtering → functional-requirements.md → Task T-08 → test-search.py → PASS