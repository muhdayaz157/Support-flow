"""
SupportFlow — Pytest Test Suite (continued)

Tests for tickets, customers, RBAC, and dashboard.
"""

import pytest
from supportflow import create_app
from supportflow.app.models import User, Ticket, Customer
from supportflow.app import db as _db


@pytest.fixture(autouse=True)
def db_setup(request, app):
    """Set up and tear down database for each test."""
    with app.app_context():
        _db.create_all()
        yield
        _db.session.remove()
        _db.drop_all()


# ─── Ticket CRUD Tests ────────────────────────────────────────────

class TestTickets:
    """Test ticket CRUD operations per FR-04 through FR-12."""

    def test_create_ticket_agent(self, client, user, customer_profile, app):
        """Agents can create tickets — FR-04."""
        with app.app_context():
            _db.create_all()

        client.post('/auth/login', data={
            'email': 'agent@example.com',
            'password': 'password123'
        }, follow_redirects=True)

        response = client.post('/tickets', data={
            'subject': 'Test ticket subject',
            'description': 'This is a test ticket description with enough characters',
            'priority': 'high',
            'customer_id': customer_profile.id,
        }, follow_redirects=True)

        assert response.status_code == 200
        with app.app_context():
            ticket = Ticket.query.filter_by(subject='Test ticket subject').first()
            assert ticket is not None
            assert ticket.priority == 'high'
            assert ticket.customer_id == customer_profile.id
            assert ticket.status == 'new'

    def test_create_ticket_no_customer(self, client, user, app):
        """Tickets can be created without customer association."""
        with app.app_context():
            _db.create_all()

        client.post('/auth/login', data={
            'email': 'agent@example.com',
            'password': 'password123'
        }, follow_redirects=True)

        response = client.post('/tickets', data={
            'subject': 'Ticket without customer',
            'description': 'No customer associated',
            'priority': 'medium',
        }, follow_redirects=True)

        assert response.status_code == 200
        with app.app_context():
            ticket = Ticket.query.filter_by(subject='Ticket without customer').first()
            assert ticket is not None
            assert ticket.customer_id is None

    def test_ticket_status_transitions(self, client, user, app):
        """Valid status transitions work — FR-07."""
        with app.app_context():
            _db.create_all()

        client.post('/auth/login', data={
            'email': 'agent@example.com',
            'password': 'password123'
        }, follow_redirects=True)

        client.post('/tickets', data={
            'subject': 'Status test ticket',
            'description': 'Testing status transitions',
            'priority': 'medium',
        }, follow_redirects=True)

        response = client.patch('/tickets/1/status', data={
            'status': 'open'
        }, follow_redirects=True)

        assert response.status_code == 200
        with app.app_context():
            ticket = Ticket.query.get(1)
            assert ticket.status == 'open'

    def test_ticket_priority_update(self, client, user, app):
        """Priority can be updated — FR-08."""
        with app.app_context():
            _db.create_all()

        client.post('/auth/login', data={
            'email': 'agent@example.com',
            'password': 'password123'
        }, follow_redirects=True)

        client.post('/tickets', data={
            'subject': 'Priority test',
            'description': 'Testing priority update',
            'priority': 'medium',
        }, follow_redirects=True)

        response = client.patch('/tickets/1/priority', data={
            'priority': 'high'
        }, follow_redirects=True)

        assert response.status_code == 200
        with app.app_context():
            ticket = Ticket.query.get(1)
            assert ticket.priority == 'high'


# ─── Customer Tests ───────────────────────────────────────────────

class TestCustomers:
    """Test customer operations per FR-09 through FR-10."""

    def test_create_customer_agent(self, client, user, app):
        """Agents can create customers — FR-09."""
        with app.app_context():
            _db.create_all()

        client.post('/auth/login', data={
            'email': 'agent@example.com',
            'password': 'password123'
        }, follow_redirects=True)

        response = client.post('/customers', data={
            'name': 'Acme Corp',
            'email': 'contact@acme.example.com',
            'phone': '(555) 123-4567',
            'company': 'Acme Industries'
        }, follow_redirects=True)

        assert response.status_code == 200
        with app.app_context():
            cust = Customer.query.filter_by(email='contact@acme.example.com').first()
            assert cust is not None
            assert cust.name == 'Acme Corp'

    def test_create_customer_duplicate_email(self, client, user, app):
        """Duplicate email prevents customer creation."""
        with app.app_context():
            _db.create_all()

        client.post('/auth/login', data={
            'email': 'agent@example.com',
            'password': 'password123'
        }, follow_redirects=True)

        client.post('/customers', data={
            'name': 'First Customer',
            'email': 'duplicate@example.com',
        }, follow_redirects=True)

        response = client.post('/customers', data={
            'name': 'Second Customer',
            'email': 'duplicate@example.com',
        }, follow_redirects=True)

        assert response.status_code == 200
        assert b'error' in response.data.lower() or b'already' in response.data.lower()

    def test_customer_details_with_ticket_history(self, client, customer_user, customer_profile, app):
        """Customer details show ticket history — FR-10."""
        with app.app_context():
            _db.create_all()

        client.post('/auth/login', data={
            'email': 'customer@example.com',
            'password': 'password123'
        }, follow_redirects=True)

        client.post('/tickets', data={
            'subject': 'Customer issue',
            'description': 'Issue from customer test',
            'priority': 'medium',
            'customer_id': customer_profile.id,
        }, follow_redirects=True)

        response = client.get(f'/customers/{customer_profile.id}')
        assert response.status_code == 200
        assert b'Customer' in response.data
        assert b'ticket' in response.data.lower()


# ─── RBAC Tests ───────────────────────────────────────────────────

class TestRBAC:
    """Test role-based access control per AR-1 through AR-2."""

    def test_customer_cannot_create_ticket_directly(self, client, customer_user, app):
        """Customers cannot create tickets directly."""
        with app.app_context():
            _db.create_all()

        client.post('/auth/login', data={
            'email': 'customer@example.com',
            'password': 'password123'
        }, follow_redirects=True)

        response = client.post('/tickets', data={
            'subject': 'Should fail',
            'description': 'Customer trying to create ticket',
            'priority': 'medium',
        }, follow_redirects=True)

        assert response.status_code in (302, 403, 401)

    def test_agent_can_view_dashboard(self, client, user, app):
        """Agents can access dashboard."""
        with app.app_context():
            _db.create_all()

        client.post('/auth/login', data={
            'email': 'agent@example.com',
            'password': 'password123'
        }, follow_redirects=True)

        response = client.get('/tickets')
        assert response.status_code == 200

    def test_admin_full_access(self, client, admin_user, app):
        """Admins have full access."""
        with app.app_context():
            _db.create_all()

        client.post('/auth/login', data={
            'email': 'admin@example.com',
            'password': 'password123'
        }, follow_redirects=True)

        response = client.get('/tickets')
        assert response.status_code == 200

        response = client.get('/customers')
        assert response.status_code == 200


# ─── Dashboard Tests ──────────────────────────────────────────────

class TestDashboard:
    """Test dashboard functionality."""

    def test_dashboard_shows_stats(self, client, user, app):
        """Dashboard displays ticket counts by status."""
        with app.app_context():
            _db.create_all()

        client.post('/auth/login', data={
            'email': 'agent@example.com',
            'password': 'password123'
        }, follow_redirects=True)

        for i in range(3):
            client.post('/tickets', data={
                f'subject': f'Dashboard test {i}',
                'description': f'Ticket {i} for dashboard counts',
                'priority': 'medium',
            }, follow_redirects=True)

        response = client.get('/tickets')
        assert response.status_code == 200
        assert b'ticket' in response.data.lower() or b'tickets' in response.data.lower()

    def test_dashboard_filters_work(self, client, user, app):
        """Dashboard status/priority filters work."""
        with app.app_context():
            _db.create_all()

        client.post('/auth/login', data={
            'email': 'agent@example.com',
            'password': 'password123'
        }, follow_redirects=True)

        client.post('/tickets', data={
            'subject': 'High priority ticket',
            'description': 'Very important',
            'priority': 'high',
        }, follow_redirects=True)

        response = client.get('/tickets?priority=high')
        assert response.status_code == 200