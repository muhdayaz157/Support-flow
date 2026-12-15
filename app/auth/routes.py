"""SupportFlow — Authentication routes (FR-01..03) + profile/settings."""
from datetime import datetime, timezone

from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required, login_user, logout_user

from app import db
from app.auth import forms
from app.models import User

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard.home'))
    form = forms.RegisterForm()
    if form.validate_on_submit():
        email = form.email.data.lower().strip()
        if User.query.filter_by(email=email).first():
            flash('That email is already registered. Try logging in.', 'error')
            return render_template('auth/register.html', form=form)
        user = User(email=email, display_name=form.display_name.data.strip())
        user.set_password(form.password.data)
        db.session.add(user)
        try:
            db.session.commit()
        except Exception:
            db.session.rollback()
            flash('Could not create your account. Please try again.', 'error')
            return render_template('auth/register.html', form=form)
        login_user(user, remember=bool(form.remember.data))
        user.last_login = datetime.now(timezone.utc)
        db.session.commit()
        flash('Account created. Welcome to SupportFlow!', 'success')
        return redirect(url_for('dashboard.home'))
    return render_template('auth/register.html', form=form)


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard.home'))
    form = forms.LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data.lower().strip()).first()
        if user and user.check_password(form.password.data):
            login_user(user, remember=bool(form.remember.data))
            user.last_login = datetime.now(timezone.utc)
            db.session.commit()
            flash(f'Welcome back, {user.display_name}!', 'success')
            nxt = request.args.get('next')
            if nxt and nxt.startswith('/'):
                return redirect(nxt)
            return redirect(url_for('dashboard.home'))
        flash('Invalid email or password.', 'error')
    return render_template('auth/login.html', form=form)


@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('auth.login'))


@auth_bp.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    """Profile management (AP-1): details + password change."""
    profile_form = forms.ProfileForm()
    password_form = forms.ChangePasswordForm()
    if request.method == 'POST':
        if profile_form.validate_on_submit():
            current_user.display_name = profile_form.display_name.data.strip()
            current_user.company = (profile_form.company.data or '').strip() or None
            current_user.phone = (profile_form.phone.data or '').strip() or None
            db.session.commit()
            flash('Profile updated.', 'success')
            return redirect(url_for('auth.profile'))
        if password_form.validate_on_submit():
            if not current_user.check_password(password_form.current_password.data):
                flash('Current password is incorrect.', 'error')
            else:
                current_user.set_password(password_form.new_password.data)
                db.session.commit()
                flash('Password changed.', 'success')
                return redirect(url_for('auth.profile'))
    else:
        profile_form.display_name.data = current_user.display_name
        profile_form.company.data = current_user.company or ''
        profile_form.phone.data = current_user.phone or ''
    return render_template('profile/settings.html',
                           profile_form=profile_form,
                           password_form=password_form)
