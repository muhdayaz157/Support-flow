"""SupportFlow — ticket forms."""
from flask_wtf import FlaskForm
from wtforms import SelectField, StringField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Length, Optional


class TicketCreateForm(FlaskForm):
    subject = StringField('Subject', validators=[
        DataRequired(message='Subject is required.'),
        Length(min=5, max=200, message='Subject must be 5–200 characters.')])
    description = TextAreaField('Description', validators=[
        DataRequired(message='Description is required.'),
        Length(min=10, message='Description must be at least 10 characters.')])
    priority = SelectField('Priority',
                           choices=[('low', 'Low'), ('medium', 'Medium'), ('high', 'High')],
                           default='medium')
    customer_id = SelectField('Customer', validators=[Optional()], coerce=str)
    assignee = SelectField('Assignee', validators=[Optional()], coerce=str)
    new_customer_name = StringField('New Customer Name', validators=[Optional(), Length(max=100)])
    new_customer_email = StringField('New Customer Email', validators=[Optional(), Length(max=120)])
    submit = SubmitField('Create Ticket')


class CommentForm(FlaskForm):
    text = TextAreaField('Comment', validators=[
        DataRequired(message='Comment cannot be empty.'),
        Length(min=1, max=5000)])
    submit = SubmitField('Add Comment')
