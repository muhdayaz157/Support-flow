"""SupportFlow — Customers routes (FR-09, FR-10)."""
from flask import (Blueprint, flash, jsonify, redirect, render_template,
                   request, url_for)
from flask_login import current_user, login_required

from app import db
from app.models import Customer, Ticket
from app.utils import staff_required

customers_bp = Blueprint('customers', __name__)


@customers_bp.route('/')
@login_required
@staff_required
def list_customers():
    q = Customer.query
    search = (request.args.get('search') or '').strip()
    if search:
        like = f'%{search}%'
        q = q.filter(Customer.name.ilike(like) | Customer.email.ilike(like))
    page = request.args.get('page', 1, type=int)
    pagination = q.order_by(Customer.last_activity_at.desc()).paginate(
        page=page, per_page=20, error_out=False)
    counts = {c.id: c.get_ticket_counts() for c in pagination.items}
    return render_template('customers/list.html', customers=pagination.items,
                           pagination=pagination, counts=counts, search=search)


@customers_bp.route('/create', methods=['GET', 'POST'])
@login_required
@staff_required
def create_customer():
    if request.method == 'POST':
        name = (request.form.get('name') or '').strip()
        email = (request.form.get('email') or '').strip().lower()
        phone = (request.form.get('phone') or '').strip() or None
        company = (request.form.get('company') or '').strip() or None
        if not name:
            flash('Customer name is required.', 'error')
        elif not email or '@' not in email:
            flash('A valid email is required.', 'error')
        elif Customer.query.filter_by(email=email).first():
            flash('A customer with that email already exists.', 'error')
        else:
            cust = Customer(name=name, email=email, phone=phone, company=company,
                            created_by=current_user.id)
            db.session.add(cust)
            db.session.commit()
            flash('Customer created.', 'success')
            return redirect(url_for('customers.detail', customer_id=cust.id))
    return render_template('customers/create.html')


@customers_bp.route('/<int:customer_id>')
@login_required
@staff_required
def detail(customer_id):
    customer = Customer.query.get_or_404(customer_id)
    tickets = customer.tickets.order_by(Ticket.created_at.desc()).limit(10).all()
    return render_template('customers/detail.html',
                           customer=customer, counts=customer.get_ticket_counts(),
                           tickets=tickets)


@customers_bp.route('/search')
@login_required
def search_json():
    """AJAX customer search for ticket creation."""
    q = (request.args.get('q') or request.args.get('search') or '').strip()
    query = Customer.query
    if q:
        like = f'%{q}%'
        query = query.filter(Customer.name.ilike(like) | Customer.email.ilike(like))
    rows = query.order_by(Customer.name).limit(10).all()
    return jsonify([{'id': c.id, 'name': c.name, 'email': c.email} for c in rows])
