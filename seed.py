"""Seed demo data:  python seed.py   (idempotent — safe to re-run)."""
from app import create_app, db
from app.models import Comment, Customer, Ticket, User

app = create_app()

with app.app_context():
    db.create_all()

    def get_or_create_user(email, name, role, password):
        u = User.query.filter_by(email=email).first()
        if not u:
            u = User(email=email, display_name=name, role=role)
            u.set_password(password)
            db.session.add(u)
            db.session.flush()
        return u

    admin = get_or_create_user('admin@supportflow.local', 'Ada Admin', 'admin', 'admin1234')
    agent = get_or_create_user('agent@supportflow.local', 'Andy Agent', 'agent', 'agent1234')
    agent2 = get_or_create_user('agent2@supportflow.local', 'Bea Agent', 'agent', 'agent1234')
    cust_user = get_or_create_user('customer@supportflow.local', 'Casey Customer', 'customer', 'customer1234')

    def get_customer(email, name, company, created_by):
        c = Customer.query.filter_by(email=email).first()
        if not c:
            c = Customer(name=name, email=email, company=company, created_by=created_by)
            db.session.add(c)
            db.session.flush()
        return c

    acme = get_customer('ops@acme.example.com', 'Acme Ops', 'Acme Corp', agent.id)
    globex = get_customer('support@globex.example.com', 'Globex Support', 'Globex', agent.id)
    initech = get_customer('hello@initech.example.com', 'Initech Team', 'Initech', admin.id)

    if Ticket.query.count() == 0:
        tickets = [
            Ticket(subject='Checkout page errors on submit',
                   description='Customers report a 500 error when submitting payment on the checkout page. Happens ~10% of attempts, mostly on mobile.',
                   priority='high', status='in_progress', customer_id=acme.id,
                   assigned_to=agent.id, created_by=agent.id),
            Ticket(subject='Add export to CSV for reports',
                   description='Requesting a CSV export on the reports page so finance can reconcile monthly.',
                   priority='medium', status='open', customer_id=globex.id,
                   assigned_to=agent2.id, created_by=agent.id),
            Ticket(subject='Password reset email not arriving',
                   description='Users on @initech.example.com never receive password reset emails. Checked spam folders.',
                   priority='high', status='new', customer_id=initech.id,
                   assigned_to=None, created_by=admin.id),
            Ticket(subject='Question about API rate limits',
                   description='What are the current API rate limits per minute for the Growth plan?',
                   priority='low', status='resolved', customer_id=acme.id,
                   assigned_to=agent.id, created_by=agent.id),
            Ticket(subject='Typo on pricing page',
                   description='The annual price for Pro is shown as $29/mo in the hero but $290/yr in the table.',
                   priority='low', status='on_hold', customer_id=globex.id,
                   assigned_to=agent2.id, created_by=agent2.id),
            Ticket(subject='SSO login loop for new workspace',
                   description='After configuring Google SSO, users loop back to the login page.',
                   priority='medium', status='open', customer_id=initech.id,
                   assigned_to=agent.id, created_by=cust_user.id),
        ]
        for t in tickets:
            db.session.add(t)
        db.session.flush()
        db.session.add_all([
            Comment(ticket_id=tickets[0].id, author_id=agent.id,
                    text='Reproduced on staging with a test card. Looking at the payment webhook now.'),
            Comment(ticket_id=tickets[0].id, author_id=admin.id,
                    text='Flagging as release blocker for Friday. Please update here when you have a fix.'),
            Comment(ticket_id=tickets[3].id, author_id=agent.id,
                    text='Growth plan allows 600 requests/minute, bursting to 900. Docs updated.'),
        ])

    db.session.commit()
    print('Seed complete.')
    print('  admin@supportflow.local / admin1234')
    print('  agent@supportflow.local / agent1234')
    print('  customer@supportflow.local / customer1234')
