from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SubmitField
from wtforms.validators import DataRequired, Email, Length, NumberRange

class RegistrationForm(FlaskForm):
    name = StringField('Full Name', validators=[DataRequired(), Length(min=2, max=50)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    age = IntegerField('Age', validators=[DataRequired(), NumberRange(min=10, max=100)])
    phone = StringField('Phone', validators=[DataRequired(), Length(min=10, max=15)])
    course = StringField('Course', validators=[DataRequired(), Length(min=2, max=50)])
    submit = SubmitField('Register')
