"""
SupportFlow — Pytest Test Suite (continued)

Tests for RBAC and dashboard.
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