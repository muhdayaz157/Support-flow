"""SupportFlow — centralized models (User, Customer, Ticket, Comment).

Single models module avoids the circular-import / conflicting-backref problems
of the earlier split layout. Roles: customer | agent | admin.
"""
from datetime import datetime, timezone

from flask_login import UserMixin
from werkzeug.security import check_password_hash, generate_password_hash

from app import db, login_manager

ROLES = ('customer', 'agent', 'admin')
PRIORITIES = ('low', 'medium', 'high')
STATUSES = ('new', 'open', 'in_progress', 'on_hold', 'resolved', 'closed')

# Canonical workflow (FR-07). `closed` is terminal.
VALID_TRANSITIONS = {
    'new': ['open', 'closed'],
    'open': ['in_progress', 'on_hold'],
    'in_progress': ['on_hold', 'resolved'],
    'on_hold': ['in_progress', 'resolved'],
    'resolved': ['closed'],
    'closed': [],
}


def _now():
    return datetime.now(timezone.utc)


class User(db.Model, UserMixin):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    display_name = db.Column(db.String(64), nullable=False, default='User')
    role = db.Column(db.String(20), nullable=False, default='customer')
    company = db.Column(db.String(100))
    phone = db.Column(db.String(30))

    registered_at = db.Column(db.DateTime(timezone=True), nullable=False, default=_now)
    last_login = db.Column(db.DateTime(timezone=True))
    last_seen = db.Column(db.DateTime(timezone=True), nullable=False, default=_now, onupdate=_now)

    assigned_tickets = db.relationship('Ticket', back_populates='assignee',
                                       foreign_keys='Ticket.assigned_to', lazy='dynamic')
    comments = db.relationship('Comment', back_populates='author', lazy='dynamic')
    customers_created = db.relationship('Customer', back_populates='creator',
                                        foreign_keys='Customer.created_by', lazy='dynamic')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def is_admin(self):
        return self.role == 'admin'

    def is_agent(self):
        return self.role in ('agent', 'admin')

    def is_customer(self):
        return self.role == 'customer'

    def get_role_display(self):
        return {'customer': 'Customer', 'agent': 'Agent', 'admin': 'Admin'}.get(self.role, self.role)

    def __repr__(self):
        return f'<User {self.email} ({self.display_name}, {self.role})>'


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


class Customer(db.Model):
    """A customer/support-contact record. `created_by` records which staff user created it."""
    __tablename__ = 'customers'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    phone = db.Column(db.String(30))
    company = db.Column(db.String(100))
    created_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    created_at = db.Column(db.DateTime(timezone=True), nullable=False, default=_now)
    last_activity_at = db.Column(db.DateTime(timezone=True), nullable=False, default=_now, onupdate=_now)

    tickets = db.relationship('Ticket', back_populates='customer', lazy='dynamic')
    creator = db.relationship('User', back_populates='customers_created', foreign_keys=[created_by])

    def get_ticket_counts(self):
        tickets = self.tickets.all()
        return {
            'total': len(tickets),
            'open': sum(1 for t in tickets if t.status in ('new', 'open', 'in_progress', 'on_hold')),
            'resolved': sum(1 for t in tickets if t.status in ('resolved', 'closed')),
        }

    def __repr__(self):
        return f'<Customer {self.id}: {self.name} ({self.email})>'


class Ticket(db.Model):
    __tablename__ = 'tickets'

    id = db.Column(db.Integer, primary_key=True)
    subject = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    priority = db.Column(db.String(10), nullable=False, default='medium')
    status = db.Column(db.String(20), nullable=False, default='new', index=True)

    customer_id = db.Column(db.Integer, db.ForeignKey('customers.id', ondelete='SET NULL'), nullable=True, index=True)
    assigned_to = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='SET NULL'), nullable=True, index=True)
    created_by = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='SET NULL'), nullable=True)

    created_at = db.Column(db.DateTime(timezone=True), nullable=False, default=_now, index=True)
    updated_at = db.Column(db.DateTime(timezone=True), nullable=False, default=_now, onupdate=_now)

    customer = db.relationship('Customer', back_populates='tickets')
    assignee = db.relationship('User', back_populates='assigned_tickets', foreign_keys=[assigned_to])
    creator = db.relationship('User', foreign_keys=[created_by])
    comments = db.relationship('Comment', back_populates='ticket', cascade='all, delete-orphan',
                               order_by='Comment.created_at')

    __table_args__ = (
        db.CheckConstraint("priority IN ('low','medium','high')", name='valid_priority'),
        db.CheckConstraint("status IN ('new','open','in_progress','on_hold','resolved','closed')", name='valid_status'),
    )

    def can_transition_to(self, new_status):
        return new_status in VALID_TRANSITIONS.get(self.status, [])

    def transition_to(self, new_status):
        if self.can_transition_to(new_status):
            self.status = new_status
            self.updated_at = _now()
            db.session.commit()
            return True, f'Ticket status updated to {new_status}.'
        valid = ', '.join(VALID_TRANSITIONS.get(self.status, [])) or 'none (closed)'
        return False, f'Invalid transition from {self.status} to {new_status}. Allowed: {valid}.'

    def update_priority(self, new_priority):
        if new_priority in PRIORITIES:
            self.priority = new_priority
            self.updated_at = _now()
            db.session.commit()
            return True, f'Ticket priority updated to {new_priority}.'
        return False, f'Invalid priority: {new_priority}.'

    def is_open(self):
        return self.status not in ('resolved', 'closed')

    def __repr__(self):
        return f'<Ticket {self.id}: {self.subject} ({self.status}, {self.priority})>'


class Comment(db.Model):
    """A conversation comment on a ticket (FR-06)."""
    __tablename__ = 'comments'

    id = db.Column(db.Integer, primary_key=True)
    ticket_id = db.Column(db.Integer, db.ForeignKey('tickets.id', ondelete='CASCADE'), nullable=False, index=True)
    author_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='SET NULL'), nullable=True)
    text = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime(timezone=True), nullable=False, default=_now)
    updated_at = db.Column(db.DateTime(timezone=True), nullable=False, default=_now, onupdate=_now)

    ticket = db.relationship('Ticket', back_populates='comments')
    author = db.relationship('User', back_populates='comments')

    def __repr__(self):
        return f'<Comment {self.id} on ticket {self.ticket_id}>'
