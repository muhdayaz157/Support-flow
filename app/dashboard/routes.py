"""SupportFlow — Dashboard + Analytics routes (AD-1)."""
from collections import Counter
from datetime import datetime, timedelta, timezone

from flask import Blueprint, render_template, request
from flask_login import login_required
from sqlalchemy import func

from app import db
from app.models import STATUSES, Customer, Ticket, User
from app.utils import accessible_ticket_query, apply_ticket_filters, staff_required

dashboard_bp = Blueprint('dashboard', __name__)


@dashboard_bp.route('/')
@dashboard_bp.route('/dashboard')
@login_required
def home():
    """Dashboard: stats cards + filterable ticket table (FR-05, FR-12)."""
    base = accessible_ticket_query()
    filtered = apply_ticket_filters(base, request.args)
    page = request.args.get('page', 1, type=int)
    pagination = filtered.order_by(Ticket.created_at.desc()).paginate(
        page=page, per_page=20, error_out=False)

    stats_row = db.session.query(
        func.count(Ticket.id).label('total'),
        func.count(Ticket.id).filter(Ticket.status == 'new').label('new_count'),
        func.count(Ticket.id).filter(Ticket.status.in_(['open', 'in_progress'])).label('open_count'),
        func.count(Ticket.id).filter(Ticket.status == 'on_hold').label('on_hold_count'),
        func.count(Ticket.id).filter(Ticket.status == 'resolved').label('resolved_count'),
        func.count(Ticket.id).filter(Ticket.status == 'closed').label('closed_count'),
        func.count(Ticket.id).filter(Ticket.priority == 'high').label('high_priority'),
    ).one()
    stats = stats_row._asdict()

    status_counts = {s: 0 for s in STATUSES}
    for s, n in db.session.query(Ticket.status, func.count(Ticket.id)).group_by(Ticket.status).all():
        status_counts[s] = n
    priority_counts = {}
    for p, n in db.session.query(Ticket.priority, func.count(Ticket.id)).group_by(Ticket.priority).all():
        priority_counts[p] = n

    customers = Customer.query.order_by(Customer.name).all()
    agents = User.query.filter(User.role.in_(['agent', 'admin'])).order_by(User.display_name).all()

    return render_template(
        'dashboard/home.html',
        tickets=pagination.items, pagination=pagination, stats=stats,
        status_counts=status_counts, priority_counts=priority_counts,
        statuses=STATUSES, priorities=('low', 'medium', 'high'),
        customers=customers, agents=agents,
        selected_status=request.args.get('status', ''),
        selected_priority=request.args.get('priority', ''),
        selected_assignee=request.args.get('assignee', ''),
        selected_customer=request.args.get('customer', ''),
        search=request.args.get('search', ''))


@dashboard_bp.route('/analytics')
@login_required
@staff_required
def analytics():
    """Analytics page: volume by day, by status/priority, agent workload (AD-2, post-MVP bonus)."""
    since = datetime.now(timezone.utc).date() - timedelta(days=30)
    rows = (db.session.query(func.date(Ticket.created_at), func.count(Ticket.id))
            .filter(func.date(Ticket.created_at) >= since.isoformat())
            .group_by(func.date(Ticket.created_at)).order_by(func.date(Ticket.created_at)).all())
    by_day = {str(d): n for d, n in rows}
    days, volumes = [], []
    for i in range(29, -1, -1):
        day = (datetime.now(timezone.utc).date() - timedelta(days=i)).isoformat()
        days.append(day)
        volumes.append(by_day.get(day, 0))

    status_counts = {s: 0 for s in STATUSES}
    for s, n in db.session.query(Ticket.status, func.count(Ticket.id)).group_by(Ticket.status).all():
        status_counts[s] = n
    priority_rows = (db.session.query(Ticket.priority, func.count(Ticket.id))
                     .group_by(Ticket.priority).all())
    priority_counts = {p: n for p, n in priority_rows}

    workload = (db.session.query(User.id, User.display_name,
                                 func.count(Ticket.id).label('n'),
                                 func.sum(func.cast(Ticket.status.in_(['resolved', 'closed']), db.Integer)).label('done'))
                .join(Ticket, Ticket.assigned_to == User.id, isouter=True)
                .filter(User.role.in_(['agent', 'admin']))
                .group_by(User.id, User.display_name)
                .order_by(func.count(Ticket.id).desc()).all())
    workload = [{'name': name, 'total': int(n or 0), 'done': int(done or 0)}
                for _id, name, n, done in workload]

    avg_resolution_hours = None
    resolved = Ticket.query.filter(Ticket.status.in_(['resolved', 'closed'])).limit(500).all()
    if resolved:
        deltas = [(t.updated_at - t.created_at).total_seconds() / 3600 for t in resolved]
        avg_resolution_hours = round(sum(deltas) / len(deltas), 1) if deltas else None

    return render_template(
        'analytics/index.html',
        days=days, volumes=volumes,
        status_counts=status_counts, priority_counts=priority_counts,
        workload=workload, avg_resolution_hours=avg_resolution_hours,
        total_tickets=Ticket.query.count(),
        open_tickets=Ticket.query.filter(Ticket.status.in_(['new', 'open', 'in_progress', 'on_hold'])).count(),
        customer_count=Customer.query.count())
