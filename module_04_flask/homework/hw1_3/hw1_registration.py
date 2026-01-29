"""
В эндпоинт /registration добавьте все валидаторы, о которых говорилось в последнем видео:

1) email (текст, обязательно для заполнения, валидация формата);
2) phone (число, обязательно для заполнения, длина — десять символов, только положительные числа);
3) name (текст, обязательно для заполнения);
4) address (текст, обязательно для заполнения);
5) index (только числа, обязательно для заполнения);
6) comment (текст, необязательно для заполнения).
"""

from flask import Flask
from flask_wtf import FlaskForm
from wtforms import IntegerField, StringField
from wtforms.validators import DataRequired, Email, NumberRange
from hw2_validators import number_length, NumberLength, UserNameValidator

app = Flask(__name__)

class RegistrationForm(FlaskForm):
    email = StringField(label='Email', validators=[DataRequired(message='Email is required'),
                                                   Email(message='Invalid email format')])
    phone = IntegerField(label='Phone', validators=[DataRequired('Phone is required'),
                                                    NumberRange(min=1000000000, max=9999999999,
                                                                message='Phone must be 10 digits')])
    phone2 = IntegerField(label='Phone2', validators=[DataRequired('Phone2 is required'),
                                                      number_length(min_length=10, max_length=10,
                                                                    message='Phone must be 10 digits')])
    phone3 = IntegerField(label='Phone3', validators=[DataRequired('Phone3 is required'),
                                                      NumberLength(min_length=10, max_length=10,
                                                                   message='Phone must be 10 digits')])
    name = StringField(label='Name', validators=[DataRequired(message='Name is required'), UserNameValidator()])
    address = StringField(label='Address', validators=[DataRequired(message='Address is required')])
    index = IntegerField(label='Index', validators=[DataRequired(message='Index is required'),
                                                    NumberRange(min=100000,
                                                                max=999999,
                                                                message='Index must be 6 digits')])
    comment = StringField(label='Comment')

    # for tests. Phone number should be string field, as first digit can be 0
    test = StringField(label='Test', validators=[NumberLength(min_length=10, max_length=10)])


@app.route("/registration", methods=["POST"])
def registration():
    form = RegistrationForm()
    if form.validate_on_submit():
        email, phone = form.email.data, form.phone.data
        return_str: str = (f'Email: {email},\n '
                           f'Phone: {phone},\n'
                           f'Phone2: {form.phone2.data},\n '
                           f'Phone3: {form.phone3.data},\n'
                           f'Name: {form.name.data},\n'
                           f'Address: {form.address.data},\n'
                           f'Index: {form.index.data},\n'
                           f'Comment: {form.comment.data},\n'
                           f'Test: {form.test.data}')

        return return_str, 200

    return f"Invalid input, {form.errors}", 400


if __name__ == "__main__":
    app.config["WTF_CSRF_ENABLED"] = False
    app.run(debug=True)
