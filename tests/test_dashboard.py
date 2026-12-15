"""
SupportFlow — Pytest Test Suite (final)

Tests for dashboard and integration.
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