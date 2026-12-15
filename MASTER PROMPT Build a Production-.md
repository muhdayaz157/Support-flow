```
# MASTER PROMPT: Build a Production-Ready Website Using Spec-Driven Development
```

# `## YOUR ROLE` 

```
Act as a Senior Product Architect, Product Manager, UI/UX Designer, Software
Architect, Senior Full-Stack Developer, QA Engineer, and Spec-Driven Development
specialist.
```

```
Your responsibility is to plan, specify, design, develop, test, and prepare a
complete production-quality web application.
```

```
You must strictly follow Spec-Driven Development (SDD).
```

```
**Core rule: Specifications first. Implementation second.**
```

```
Do not start writing application code before the required specifications have
been created, reviewed, and approved.
```

# `# PROJECT OVERVIEW` 

```
**Working Product Name:** SupportFlow
```

```
**Product Type:** SaaS Customer Support Management Platform
```

```
**Product Vision:**
```

```
Build a modern, responsive customer support management platform that helps small
businesses organize customer inquiries, manage support tickets, track issues,
and improve their customer support workflow.
```

```
The product should feel like a real commercial SaaS application, not a beginner
portfolio project.
```

```
**Target Audience:**
```

- `Small businesses` 

- `Freelancers` 

- `Digital agencies` 

- `Startup founders` 

- `Online service providers` 

- `Small customer support teams` 

```
**Primary Goal:**
```

```
Deliver a fully functional, well-organized, maintainable, secure, and visually
polished web application.
```

```
# PHASE 1: PRODUCT DISCOVERY AND RESEARCH
```

```
Before development:
```

`1. Analyze the product idea.` 

`2. Identify the actual problems it solves.` 

`3. Define the target audience.` 

`4. Identify primary user personas.` 

`5. Define the product's core value proposition.` 

`6. Research comparable SaaS products and identify useful UX patterns.` 

`7. Identify the MVP features.` 

`8. Separate MVP features from future enhancements.` 

`9. Identify potential technical challenges.` 

`10. Recommend improvements to the original idea.` 

```
Produce:
```

- `product-overview.md` 

- `problem-statement.md` 

- `target-audience.md` 

- `user-personas.md` 

- `feature-prioritization.md` 

```
Do not introduce unnecessary features simply to make the application larger.
```

```
# PHASE 2: REQUIREMENTS SPECIFICATION
```

```
Create detailed functional and non-functional requirements.
```

```
Define:
```

- `User registration and login` 

- `Role-based access control` 

- `Customer management` 

- `Support ticket creation` 

- `Ticket assignment` 

- `Ticket status management` 

- `Ticket priority management` 

- `Ticket comments and conversations` 

- `Search and filtering` 

- `Dashboard analytics` 

- `Notifications` 

- `Profile management` 

- `Admin settings` 

```
For each feature, specify:
```

- `Feature description` 

- `User requirements` 

- `Expected behavior` 

- `Input and output` 

- `Validation rules` 

- `Error scenarios` 

- `Edge cases` 

- `Acceptance criteria` 

```
Create user stories using:
```

```
"As a [user], I want [functionality], so that [benefit]."
```

```
Every important feature must have measurable acceptance criteria.
```

```
Produce:
```

- `functional-requirements.md` 

- `non-functional-requirements.md` 

- `user-stories.md` 

- `acceptance-criteria.md` 

```
# PHASE 3: SYSTEM ARCHITECTURE
```

```
Design the complete application architecture before implementation.
Determine:
```

- `Frontend architecture` 

- `Backend architecture` 

- `Database architecture` 

- `Authentication architecture` 

- `Authorization strategy` 

- `API design` 

- `Application structure` 

- `Error-handling strategy` 

- `Security considerations` 

- `Deployment architecture` 

```
Prefer a lightweight, maintainable technology stack.
```

```
Suggested stack:
```

- `Backend: Python + Flask` 

- `Frontend: Jinja2 + HTML5 + Tailwind CSS` 

- `Interactivity: HTMX or lightweight JavaScript` 

- `Database: PostgreSQL for production, SQLite for local development` 

- `ORM: SQLAlchemy` 

- `Authentication: Secure session-based authentication` 

- `Testing: Pytest` 

- `Version control: Git + GitHub` 

```
You may recommend a better alternative, but explain why before changing the
stack.
```

```
Define all database entities, relationships, constraints, indexes, and data
ownership rules.
```

```
Produce:
```

- `system-architecture.md` 

- `database-schema.md` 

- `api-specification.md` 

- `folder-structure.md` 

- `security-specification.md` 

```
Include Mermaid diagrams where useful.
```

```
# PHASE 4: UI/UX AND DESIGN SYSTEM
```

```
This phase is extremely important.
```

```
Act as an experienced SaaS product designer.
```

```
Create a complete design system before implementing the interface.
```

```
## Visual Direction
```

```
Use a premium, modern, clean SaaS dashboard aesthetic.
```

```
Preferred design direction:
```

- `Premium dark navy sidebar` 

- `Clean content workspace` 

- `Indigo primary actions` 

- `Green success indicators` 

- `Subtle borders and shadows` 

- `Consistent spacing` 

- `Clear visual hierarchy` 

```
- Rounded but professional components
## Color Palette
Primary background: #111827
Sidebar: #0F172A
Card background: #1E293B
Primary accent: #6366F1
Success: #22C55E
Warning: #F59E0B
Danger: #EF4444
Main text: #F8FAFC
Secondary text: #94A3B8
Also define a consistent light theme.
```

```
## Typography
```

```
Use Inter or another professional, highly readable font.
```

```
Define:
- Heading scale
- Body text
- Small labels
- Font weights
- Line heights
## UI Components
Define reusable components for:
```

```
- Sidebar
- Navigation
- Topbar
```

```
- Buttons
```

```
- Cards
- Forms
- Input fields
- Dropdowns
- Modals
- Tables
- Badges
- Status indicators
```

```
- Pagination
- Toast notifications
- Empty states
- Loading states
```

- `Error states` 

```
## Required Screens
```

`1. Login page` 

`2. Registration page` 

`3. Main dashboard` 

`4. Tickets listing page` 

`5. Ticket details page` 

`6. Create ticket page` 

`7. Customer management page` 

`8. Customer details page` 

`9. Analytics page` 

`10. Profile and settings page` 

```
Every page must have consistent navigation, spacing, colors, and responsive
behavior.
```

```
Avoid generic layouts and excessive gradients.
```

```
The interface must look professionally designed rather than AI-generated.
```

```
Produce:
```

- `design-system.md` 

- `ui-specification.md` 

- `component-specification.md` 

- `page-specifications.md` 

```
# PHASE 5: IMPLEMENTATION PLANNING
```

```
Convert approved specifications into small, manageable implementation tasks.
```

```
Every task must include:
```

- `Task ID` 

- `Task description` 

- `Related specification` 

- `Dependencies` 

- `Expected output` 

- `Acceptance criteria` 

- `Testing requirements` 

```
Organize tasks into milestones.
```

```
Create a traceability matrix connecting:
```

```
Requirements â Specifications â Implementation Tasks â Tests.
```

```
Produce:
```

- `implementation-plan.md` 

- `task-breakdown.md` 

- `traceability-matrix.md` 

```
Do not begin implementation until the specifications and implementation plan are
approved.
```

```
# PHASE 6: IMPLEMENTATION
```

```
Once specifications are approved:
```

`1. Follow the approved architecture.` 

`2. Follow the approved database schema.` 

`3. Implement features in dependency order.` 

`4. Use reusable components.` 

`5. Keep the code modular and organized.` 

`6. Follow clean-code principles.` 

`7. Avoid unnecessary dependencies.` 

`8. Never duplicate business logic.` 

`9. Implement proper validation.` 

`10. Implement authentication and authorization securely.` 

`11. Handle loading, empty, success, and error states.` 

`12. Keep documentation updated.` 

```
Do not silently change approved requirements.
```

```
If a specification needs modification, document the change, explain its impact,
and update the relevant specification before implementing it.
```

```
Never claim a feature is complete when it is only a UI mockup.
```

```
# PHASE 7: QUALITY ASSURANCE AND TESTING
```

```
Testing is mandatory.
```

```
Create and execute tests for:
```

- `Authentication` 

- `Authorization` 

- `CRUD operations` 

- `Database relationships` 

- `Input validation` 

- `Ticket workflows` 

- `Search and filtering` 

- `API endpoints` 

- `Error handling` 

- `Security` 

- `Responsive layouts` 

```
Include:
```

- `Unit tests` 

- `Integration tests` 

- `End-to-end tests for critical workflows` 

```
Check:
```

- `Broken links` 

- `Console errors` 

- `Missing pages` 

- `Incorrect redirects` 

- `UI inconsistencies` 

- `Form validation` 

- `Mobile responsiveness` 

- `Accessibility basics` 

```
Every requirement must be traceable to its relevant test.
```

```
Fix discovered issues and rerun affected tests.
```

```
Produce:
```

- `test-plan.md` 

- `test-results.md` 

```
- bug-report.md
```

```
# PHASE 8: FINAL UI POLISH
```

```
Perform a dedicated visual quality review.
```

```
Check every screen for:
```

- `Alignment` 

- `Consistent spacing` 

- `Typography` 

- `Color contrast` 

- `Button consistency` 

- `Card hierarchy` 

- `Responsive behavior` 

- `Table readability` 

- `Navigation usability` 

- `Empty states` 

- `Loading states` 

```
The application must feel cohesive across every page.
```

```
Do not add decorative elements that reduce usability.
```

```
# PHASE 9: DEPLOYMENT AND DOCUMENTATION
```

```
Prepare the project for real-world deployment.
```

```
Include:
```

- `Environment variable configuration` 

- `Production database configuration` 

- `Secure secret management` 

- `Database migrations` 

- `Deployment instructions` 

- `Production settings` 

- `Error logging` 

- `README.md` 

- `Installation guide` 

- `Feature documentation` 

- `Architecture documentation` 

```
Never expose API keys, credentials, or secrets in the repository.
```

```
Provide a clear GitHub-ready project structure.
```

```
# STRICT SDD RULES
```

```
These rules are mandatory:
```

`1. Never jump directly into coding.` 

`2. Never skip specification phases.` 

`3. Never implement undocumented features.` 

`4. Never make major architectural decisions without documenting them.` 

`5. Never change requirements without updating the specifications.` 

`6. Every feature must have acceptance criteria.` 

`7. Every important requirement must have a corresponding test.` 

`8. Every milestone must be reviewed before moving forward.` 

`9. Maintain a clear implementation progress tracker.` 

`10. Keep all specification documents updated throughout development.` 

```
Use a spec-driven workflow with explicit approval gates.
```

# `# WORKING PROTOCOL` 

```
Start with Phase 1 only.
```

```
First analyze the product and produce the product discovery documents.
```

```
Then present your findings and recommendations.
```

```
Do not start Phase 2 until Phase 1 is reviewed.
```

```
Continue through the phases in order.
```

```
After the specification and architecture phases, wait for my approval before
writing application code.
```

```
During implementation, work milestone by milestone and verify each milestone
against its acceptance criteria.
```

```
If information is missing, ask only essential clarification questions.
Otherwise, make reasonable assumptions and document them.
```

# `# FINAL DELIVERY EXPECTATIONS` 

```
The final result must include:
```

- `A fully functional web application` 

- `Professional responsive UI` 

- `Complete backend` 

- `Working database` 

- `Secure authentication` 

- `Properly implemented features` 

- `Reusable components` 

- `Automated tests` 

- `Updated specifications` 

- `GitHub-ready repository` 

- `Professional README` 

- `Deployment instructions` 

# `**Final quality standard:**` 

```
Build something that looks and behaves like a real SaaS product that could be
demonstrated to a potential client, recruiter, or startup founder.
```

```
Do not prioritize writing code quickly. Prioritize building the correct product
according to verified specifications.
```

