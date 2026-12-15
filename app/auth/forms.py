"""SupportFlow — Authentication Forms (WTForms + CSRF)."""

from flask_wtf import FlaskForm
from wtforms import BooleanField, PasswordField, StringField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, Length


class RegisterForm(FlaskForm):
    email = StringField('Email', validators=[
        DataRequired(message='Email is required.'),
        Email(message='Please enter a valid email address.'),
        Length(max=120)])
    password = PasswordField('Password', validators=[
        DataRequired(message='Password is required.'),
        Length(min=8, message='Password must be at least 8 characters.')])
    confirm_password = PasswordField('Confirm Password', validators=[
        DataRequired(message='Please confirm your password.'),
        EqualTo('password', message='Passwords must match.')])
    display_name = StringField('Display Name', validators=[
        DataRequired(message='Display name is required.'),
        Length(max=64)])
    remember = BooleanField('Remember Me')
    submit = SubmitField('Create Account')


class LoginForm(FlaskForm):
    email = StringField('Email', validators=[
        DataRequired(message='Email is required.'),
        Email(message='Please enter a valid email address.')])
    password = PasswordField('Password', validators=[DataRequired(message='Password is required.')])
    remember = BooleanField('Remember Me')
    submit = SubmitField('Log In')


class ProfileForm(FlaskForm):
    display_name = StringField('Display Name', validators=[
        DataRequired(message='Display name is required.'), Length(max=64)])
    company = StringField('Company', validators=[Length(max=100)])
    phone = StringField('Phone', validators=[Length(max=30)])
    submit = SubmitField('Save Changes')


class ChangePasswordForm(FlaskForm):
    current_password = PasswordField('Current Password', validators=[DataRequired()])
    new_password = PasswordField('New Password', validators=[
        DataRequired(), Length(min=8, message='New password must be at least 8 characters.')])
    confirm_password = PasswordField('Confirm New Password', validators=[
        DataRequired(), EqualTo('new_password', message='Passwords must match.')])
    submit = SubmitField('Change Password')
