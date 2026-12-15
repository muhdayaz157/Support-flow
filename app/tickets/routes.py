"""SupportFlow — Tickets routes (FR-04..08, FR-11, FR-12) + comments (FR-06)."""
from datetime import datetime, timezone

from flask import (Blueprint, flash, jsonify, redirect, render_template,
                   request, url_for)
from flask_login import current_user, login_required

from app import db
from app.models import PRIORITIES, STATUSES, VALID_TRANSITIONS, Comment, Customer, Ticket, User
from app.tickets.forms import CommentForm, TicketCreateForm
from app.utils import accessible_ticket_query, admin_required, apply_ticket_filters, staff_required, wants_json

tickets_bp = Blueprint('tickets', __name__)


def _ticket_or_404(ticket_id):
    ticket = accessible_ticket_query().filter_by(id=ticket_id).first()
    if ticket is None:
        from flask import abort
        abort(404)
    return ticket


def _agents():
    return User.query.filter(User.role.in_(['agent', 'admin'])).order_by(User.display_name).all()


@tickets_bp.route('/new', methods=['GET', 'POST'])
@login_required
def create():
    """Create ticket — FR-04. Agents/admins create directly; customers get a form too."""
    form = TicketCreateForm()
    form.customer_id.choices = [('', 'No customer')] + [
        (str(c.id), f'{c.name} ({c.email})') for c in Customer.query.order_by(Customer.name).all()]
    form.assignee.choices = [('', 'Unassigned')] + [
        (str(u.id), f'{u.display_name} ({u.email})') for u in _agents()]

    if form.validate_on_submit():
        customer_id = None
        if form.customer_id.data:
            customer_id = int(form.customer_id.data)
            if not db.session.get(Customer, customer_id):
                flash('Selected customer not found.', 'error')
                return render_template('tickets/create.html', form=form)
        elif (form.new_customer_name.data or '').strip():
            email = (form.new_customer_email.data or '').strip().lower()
            if not email or '@' not in email:
                flash('Enter a valid email for the new customer.', 'error')
                return render_template('tickets/create.html', form=form)
            existing = Customer.query.filter_by(email=email).first()
            if existing:
                customer_id = existing.id
            else:
                cust = Customer(name=form.new_customer_name.data.strip(), email=email,
                                created_by=current_user.id)
                db.session.add(cust)
                db.session.flush()
                customer_id = cust.id

        assigned_to = int(form.assignee.data) if form.assignee.data else None
        if assigned_to and not current_user.is_agent():
            assigned_to = None  # customers cannot self-assign

        ticket = Ticket(
            subject=form.subject.data.strip(),
            description=form.description.data.strip(),
            priority=form.priority.data,
            status='new',
            customer_id=customer_id,
            assigned_to=assigned_to,
            created_by=current_user.id,
        )
        db.session.add(ticket)
        db.session.commit()
        flash('Ticket created.', 'success')
        return redirect(url_for('tickets.detail', ticket_id=ticket.id))
    return render_template('tickets/create.html', form=form)


@tickets_bp.route('/<int:ticket_id>')
@login_required
def detail(ticket_id):
    ticket = _ticket_or_404(ticket_id)
    form = CommentForm()
    return render_template('tickets/detail.html', ticket=ticket, form=form,
                           valid_next=VALID_TRANSITIONS.get(ticket.status, []),
                           agents=_agents() if current_user.is_admin() else [],
                           can_manage=current_user.is_agent())


@tickets_bp.route('/<int:ticket_id>/comments', methods=['POST'])
@login_required
def add_comment(ticket_id):
    ticket = _ticket_or_404(ticket_id)
    form = CommentForm()
    if not form.validate_on_submit():
        if wants_json():
            return jsonify({'success': False, 'error': 'Comment cannot be empty.'}), 400
        flash('Comment cannot be empty.', 'error')
        return redirect(url_for('tickets.detail', ticket_id=ticket.id))
    comment = Comment(ticket_id=ticket.id, author_id=current_user.id,
                      text=form.text.data.strip())
    db.session.add(comment)
    ticket.updated_at = datetime.now(timezone.utc)
    db.session.commit()
    if wants_json():
        return jsonify({'success': True, 'message': 'Comment added.',
                        'comment': {'id': comment.id, 'text': comment.text,
                                    'author': current_user.display_name,
                                    'created_at': comment.created_at.strftime('%b %d, %Y %I:%M %p')}})
    flash('Comment added.', 'success')
    return redirect(url_for('tickets.detail', ticket_id=ticket.id))


def _payload():
    if request.is_json:
        return request.get_json(silent=True) or {}
    return request.form


@tickets_bp.route('/<int:ticket_id>/status', methods=['POST', 'PATCH'])
@login_required
@staff_required
def update_status(ticket_id):
    ticket = Ticket.query.get_or_404(ticket_id)
    new_status = (_payload().get('status') or '').strip()
    if new_status not in STATUSES:
        return (jsonify({'success': False, 'error': f'Unknown status: {new_status}'}), 400) if wants_json() else _fail('Unknown status.')
    ok, msg = ticket.transition_to(new_status)
    if ok:
        if wants_json():
            return jsonify({'success': True, 'message': msg,
                            'ticket': {'id': ticket.id, 'status': ticket.status}})
        flash(msg, 'success')
    else:
        if wants_json():
            return jsonify({'success': False, 'error': msg}), 400
        flash(msg, 'error')
    return redirect(url_for('tickets.detail', ticket_id=ticket.id))


@tickets_bp.route('/<int:ticket_id>/priority', methods=['POST', 'PATCH'])
@login_required
@staff_required
def update_priority(ticket_id):
    ticket = Ticket.query.get_or_404(ticket_id)
    new_priority = (_payload().get('priority') or '').strip()
    if new_priority not in PRIORITIES:
        return (jsonify({'success': False, 'error': 'Invalid priority.'}), 400) if wants_json() else _fail('Invalid priority.')
    ok, msg = ticket.update_priority(new_priority)
    if ok:
        if wants_json():
            return jsonify({'success': True, 'message': msg,
                            'ticket': {'id': ticket.id, 'priority': ticket.priority}})
        flash(msg, 'success')
    else:
        if wants_json():
            return jsonify({'success': False, 'error': msg}), 400
        flash(msg, 'error')
    return redirect(url_for('tickets.detail', ticket_id=ticket.id))


@tickets_bp.route('/<int:ticket_id>/assign', methods=['POST', 'PATCH'])
@login_required
@admin_required
def assign(ticket_id):
    ticket = Ticket.query.get_or_404(ticket_id)
    raw = _payload().get('assignee_id') or _payload().get('assigned_to')
    try:
        uid = int(raw) if raw not in (None, '', 'None') else None
    except (TypeError, ValueError):
        uid = None
    if uid is not None:
        user = db.session.get(User, uid)
        if not user or user.role not in ('agent', 'admin'):
            return (jsonify({'success': False, 'error': 'Assignee must be an agent or admin.'}), 400) if wants_json() else _fail('Assignee must be an agent or admin.')
    ticket.assigned_to = uid
    ticket.updated_at = datetime.now(timezone.utc)
    db.session.commit()
    name = ticket.assignee.display_name if ticket.assignee else 'Unassigned'
    if wants_json():
        return jsonify({'success': True, 'message': f'Assigned to {name}.',
                        'ticket': {'id': ticket.id, 'assigned_to': ticket.assigned_to, 'assignee_name': name}})
    flash(f'Assigned to {name}.', 'success')
    return redirect(url_for('tickets.detail', ticket_id=ticket.id))


def _fail(msg):
    flash(msg, 'error')
    return redirect(request.referrer or url_for('dashboard.home'))
