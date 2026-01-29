from flask import Flask, request
from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField
from typing import Tuple, Dict, Any
import re

app = Flask(__name__)

class RegistrationForm(FlaskForm):
    email: str = StringField()
    phone: int = IntegerField()
    name: str = StringField()
    address: str = StringField()
    index: int = IntegerField()
    comment: str = StringField()

def check_fields_not_empty(form_data: Dict[str, Any]) -> str:
    error_str: str = ''
    pattern: str = r'[A-ZА-Я][a-zA-Zа-яА-Я]+ [A-ZА-Я]\.[A-ZА-Я]\.'
    for k, v in form_data.items():
        if not v:
            error_str += f'Error: parameter {k} empty value "{v}"\n'
        elif k == 'phone' and len(str(v)) != 10:
            error_str += f'Error: parameter {k} should be 10 digits. Current value: {str(v)}\n'
        elif k == 'name' and not re.match(pattern=pattern, string=v):
            error_str += f'Error: parameter {k} incorrect name. Current value: {str(v)}\n'


    return error_str



@app.route(rule='/form', methods=['POST'])
def endpoint_form() -> Tuple[str, int]:
    form: RegistrationForm = RegistrationForm()

    if not form.validate_on_submit():
        return_str: str = f'Invalid data: {form.errors}'
        return return_str, 400

    form_data_dict: Dict[str, Any] = form.data
    errors_form_empty_fields: str = check_fields_not_empty(form_data=form_data_dict)

    if errors_form_empty_fields:
        return errors_form_empty_fields, 400





    email, phone = form.email.data, form.phone.data


    return_str: str = f'Form email: {email}, phone: +7{phone}'
    return return_str, 200




if __name__ == '__main__':

    app.config['WTF_CSRF_ENABLED'] = False

    app.run(debug=True)
