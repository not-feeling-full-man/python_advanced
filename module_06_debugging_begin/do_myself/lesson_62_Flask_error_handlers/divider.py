import math
from typing import Optional

from flask import Flask
from flask_wtf import FlaskForm
from werkzeug.exceptions import InternalServerError
from wtforms import IntegerField, FloatField
from wtforms.validators import InputRequired

app = Flask(__name__)


class DivideForm(FlaskForm):
    a = IntegerField(validators=[InputRequired()])
    b = IntegerField(validators=[InputRequired()])

class Formula1Form(FlaskForm):
    x = FloatField(validators=[InputRequired()])

class Formula2Form(FlaskForm):
    x = FloatField(validators=[InputRequired()])
    n = IntegerField(validators=[InputRequired()])

@app.route('/formula1', methods=['POST'])
def formula1():
    form = Formula1Form()
    if form.validate_on_submit():
        x: float = form.x.data

        result = math.sin(x) / x

        return f'sin({x}) / {x} = {result:.2f}'

    return f'Bad request. Error: {form.errors}', 400


@app.route('/formula2', methods=['POST'])
def formula2():
    form = Formula2Form()
    if form.validate_on_submit():
        x, n = form.x.data, form.n.data

        result: float = 0.0

        for i in range(1, n + 1):
            result += 1.0 / (i * x)

        return f'Result is {result:.2f}'

    return f'Bad request. Error: {form.errors}', 400

@app.route('/divide', methods=['POST'])
def divide():
    form = DivideForm()
    if form.validate_on_submit():
        a, b = form.a.data, form.b.data

        return f'a /b = {a / b:.2f}'
    return f'Bad request. Error: {form.errors}', 400

# Python Exceptions Hierarchy
# https://docs-python.ru/tutorial/vstroennye-iskljuchenija-interpretator-python/ierarhija-vstroennyh-iskljuchenij/


@app.errorhandler(InternalServerError)
def handle_exception_internal_server_error(e: InternalServerError):
    """
     Trying to access a file with data.
        File not found in case no file found or no access to file.
        OSError in case slow connection to file
    :param e:
    :return:
    """
    # to be compliant with old version flask
    original: Optional[Exception] = getattr(e, 'original_exception', None)

    if isinstance(original, FileNotFoundError):
        print(f'Tried to access {original.filename}. Exception info: {original.strerror}\n')
    elif isinstance(original, OSError):
        print(f'Unable to access a card from file. Exception info: {original.strerror}\n')
    return 'Internal server error', 500


@app.errorhandler(ZeroDivisionError)
def handle_exception(e: ZeroDivisionError):
    return f'Do not divide by zero!', 400



if __name__ == '__main__':
    app.config['WTF_CSRF_ENABLED'] = False
    app.run()