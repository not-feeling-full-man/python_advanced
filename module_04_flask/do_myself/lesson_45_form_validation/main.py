from flask import Flask
from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField
from wtforms.validators import InputRequired, Email, NumberRange

app = Flask(__name__)

class RegistrationForm(FlaskForm):
    email = StringField('Email', validators=[InputRequired(), Email()])
    phone = IntegerField('Phone', validators=[InputRequired(), NumberRange(min=1000000000, max=9999999999)])
    name = StringField('Name', validators=[InputRequired()])
    address = StringField('Address', validators=[InputRequired()])
    index = IntegerField('Index', validators=[InputRequired(), NumberRange(min=100000, max=999999)])
    comment = StringField('Comment')


@app.route(rule='/registration', methods=['GET', 'POST'])
def endpoint_registration():
    form = RegistrationForm()

    if form.validate_on_submit():
        # Обработка данных формы
        email = form.email.data
        phone = form.phone.data
        name = form.name.data
        return_str = f'Email: {email}, Phone: {phone}, Name: {name}'
        return return_str
    else:
        return_str = f'Error: {form.errors}'
        return return_str

if __name__ == '__main__':

    app.config['WTF_CSRF_ENABLED'] = False

    app.run(debug=True)