# User Personas

## 1. Alex — Freelance Developer (Solo Supporter)
**Background:** Independent contractor who builds websites for small businesses. Handles all client communication and support personally.
**Goals:**
- Track client requests without email chaos
- Respond to clients promptly to maintain reputation
- Have a history of past issues for context on new requests
- Minimal setup time — wants to be operational in 15 minutes
**Pain Points:**
- Client emails get lost in personal inbox
- No way to prioritize urgent vs. routine requests
- Forget to follow up on older requests
- Can't show clients the status of their requests
**How SupportFlow Helps:**
- All client requests funneled into one ticket system
- Priority tagging ensures urgent issues get attention first
- Ticket status visible to clients — they know when to expect a reply
- Customer profile stores past issues for context
- Works on laptop, works on phone — responsive design
**Tech Comfort:** Comfortable with SaaS products, minimal admin overhead desired

---

## 2. Priya — Agency Account Manager (Manages 8 Clients)
**Background:** Works at a digital agency supporting multiple client accounts. Oversees a team of 3 support agents plus 2 junior staff.
**Goals:**
- Keep each client's support separate and organized
- Ensure junior agents only see their assigned tickets
- Have visibility into overall team workload and performance
- Identify recurring issues across clients
- Track SLA commitments for enterprise clients
**Pain Points:**
- Ticket data gets mixed between clients
- Junior agents escalate too much or miss critical issues
- No overview of team capacity and backlog
- Can't report on response times for client meetings
- Manual status updates waste billable hours
**How SupportFlow Helps:**
- Role-based access: admins see all; agents see assigned; junior view-only
- Each client = separate workspace / data isolation
- Dashboard shows team workload across all clients
- SLA tracking flags approaching deadlines
- Analytics show common issue types per client
- Ticket assignment and re-assignment with audit trail
**Tech Comfort:** Comfortable with feature-rich SaaS, expects granular controls

---

## 3. Carlos — Small Business Owner (Boutique Retail)
**Background:** Owns a boutique retail shop with one employee handling customer support alongside other duties.
**Goals:**
- Manage order questions, return requests, and product inquiries
- Track which customers have outstanding issues
- Get insights into common customer questions to improve products
- Simple interface — doesn't want to learn complex software
- Mobile-accessible — checks tickets from phone while out of shop
**Pain Points:**
- Limited time to learn new software
- Budget constraints — expects low-cost or free tier
- Needs simplicity over feature richness
- Worries about data security with customer information
**How SupportFlow Helps:**
- Clean, intuitive interface designed for non-technical users
- Free tier sufficient for basic needs; paid tier optional as they grow
- Easy onboarding — can start managing tickets in 10 minutes
- Responsive design works on phone and shop computer
- Customer data stored locally (SQLite) or optionally PostgreSQL
- Clear visual hierarchy — can find what they need at a glance
**Tech Comfort:** Basic computer user; prefers obvious UI over complex workflows

---

## 4. Sophie — Startup CTO (Early-Stage SaaS)
**Background:** Co-founder of a new SaaS product. Early customers are signing up and encountering issues. Needs to establish support processes from day one.
**Goals:**
- Establish good support habits from the beginning
- Support process that scales as customer base grows from 10 to 1,000
- Integrate support with product usage data
- Have metrics to show investors about customer success
- System that can handle increased load without re-architecting
**Pain Points:**
- Early support is ad-hoc and inconsistent
- Need to demonstrate traction to investors
- Don't want to build custom support software from scratch
- System needs to be reliable — can't lose customer tickets
- Want flexibility to customize as product evolves
**How SupportFlow Helps:**
- Full feature set available immediately — no need to build basic functionality
- Role-based access ready when team grows from 1 to 5 people
- Analytics dashboard shows metrics investors care about (response time, volume)
- Database: SQLite for dev, PostgreSQL for production — seamless transition
- Open architecture — can add custom fields, integrations later
- Authentication secure from day one — doesn't have to worry about it
**Tech Comfort:** Very comfortable with developer tools, expects API, customization options

---

## 5. Marcus — Help Desk Coordinator (12-Person Support Team)
**Background:** Works at a mid-sized company with a dedicated support department. Reports to the operations manager.
**Goals:**
- Balance workload across 12 agents
- Ensure no tickets fall through cracks during shift changes
- Track agent performance and resolution times
- Identify bottlenecks in the support workflow
- Generate reports for monthly reviews
**Pain Points:**
- Shift handovers — what's pending from previous shift?
- No way to see who's overloaded vs. underutilized
- Can't quickly find customer history during calls
- Manual reporting takes hours each month
- Need to maintain audit trail for compliance
**How SupportFlow Helps:**
- Workload balancing — see agent ticket counts at a glance
- Ticket assignment with clear ownership and history
- Analytics: average resolution time, tickets per agent, SLA compliance
- Ticket comments and conversation threading — context preserved across shifts
- Search and filtering — find any ticket in seconds
- Exportable reports (future phase) — data for reviews
**Tech Comfort:** Comfortable with enterprise software, expects SSO, audit logs, exports

---

## Summary of Persona Needs

| Persona | Primary Goal | Key Features Needed | Access Level |
|---------|-------------|--------------------|--------------|
| Alex (Freelancer) | Track client requests simply | Ticket creation, assignment, status, basic search | Single user — full access |
| Priya (Agency) | Keep clients separate, team visibility | RBAC, multi-client, dashboard, analytics | Admin: full; Agents: assigned only; Junior: view/comment |
| Carlos (Small Biz) | Simple order/return management | Ticket basics, customer list, basic analytics | Two users — both full access |
| Sophie (Startup CTO) | Scale from day one | Full feature set, PostgreSQL migration, metrics | Full team — role-based |
| Marcus (Coordinator) | Team performance & workload | Workload view, analytics, search, reporting | All agents + managers |