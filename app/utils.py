"""SupportFlow — shared helpers: access control, filtering, flashes."""

from functools import wraps

from flask import flash, jsonify, redirect, request, url_for
from flask_login import current_user


def wants_json():
    """True when the caller is HTMX/AJAX/fetch asking for JSON or a partial."""
    return (
        request.headers.get('HX-Request') == 'true'
        or request.is_json
        or request.headers.get('Accept', '').startswith('application/json')
    )


def json_error(message, status=400):
    return jsonify({'success': False, 'error': message}), status


def guard(predicate, message='You do not have permission to do that.'):
    """Return (ok, response). If not ok, response is a JSON error or a redirect+flash."""
    if predicate:
        return True, None
    if wants_json():
        return False, json_error(message, 403)
    flash(message, 'error')
    return False, redirect(url_for('dashboard.home'))


def staff_required(fn):
    """Decorator: agent or admin only."""
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not current_user.is_agent():
            if wants_json():
                return json_error('Agents and admins only.', 403)
            flash('Agents and admins only.', 'error')
            return redirect(url_for('dashboard.home'))
        return fn(*args, **kwargs)
    return wrapper


def admin_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not current_user.is_admin():
            if wants_json():
                return json_error('Admins only.', 403)
            flash('Admins only.', 'error')
            return redirect(url_for('dashboard.home'))
        return fn(*args, **kwargs)
    return wrapper


def accessible_ticket_query():
    """Tickets the current user may see.

    - admin: everything
    - agent: everything (can pick up any ticket; assignment is a workflow aid)
    - customer: tickets linked to a Customer record they created,
      plus tickets they created themselves.
    """
    from app.models import Ticket, Customer
    q = Ticket.query
    if current_user.is_customer():
        my_customer_ids = [c.id for c in Customer.query.filter_by(created_by=current_user.id).all()]
        from sqlalchemy import or_
        q = q.filter(or_(
            Ticket.customer_id.in_(my_customer_ids) if my_customer_ids else False,
            Ticket.created_by == current_user.id,
        ))
    return q


def apply_ticket_filters(query, args):
    """Apply status/priority/search/assignee/customer filters from request args."""
    from sqlalchemy import or_
    from app.models import Ticket

    status = (args.get('status') or '').strip()
    if status:
        query = query.filter(Ticket.status == status)
    priority = (args.get('priority') or '').strip()
    if priority:
        query = query.filter(Ticket.priority == priority)
    search = (args.get('search') or '').strip()
    if search:
        like = f'%{search}%'
        query = query.filter(or_(Ticket.subject.ilike(like), Ticket.description.ilike(like)))
    assignee = (args.get('assignee') or '').strip()
    if assignee.isdigit():
        query = query.filter(Ticket.assigned_to == int(assignee))
    customer = (args.get('customer') or '').strip()
    if customer.isdigit():
        query = query.filter(Ticket.customer_id == int(customer))
    return query
