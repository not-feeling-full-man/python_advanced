"""
Довольно неудобно использовать встроенный валидатор NumberRange для ограничения числа по его длине.
Создадим свой для поля phone. Создайте валидатор обоими способами.
Валидатор должен принимать на вход параметры min и max — минимальная и максимальная длина,
а также опциональный параметр message (см. рекомендации к предыдущему заданию).
"""
import re
from typing import Optional

from flask_wtf import FlaskForm
from wtforms import Field, validators


def number_length(min_length: int=None, max_length: int=None, message: Optional[str] = None):
    """ number_length validator as decorator."""
    if min_length is None and max_length is None:
        raise ValueError('Either min or max must be set.')
    if message is None:
        message = f'Field must be between {str(min_length)} and {str(max_length)} integers long.'
    def _number_length(form: FlaskForm, field: Field):
        """ Wrapped for validator."""
        pattern_string: str = r'^\d{' + str(min_length) + ',' + str(max_length) + '}$'
        pattern = re.compile(pattern_string)
        if not pattern.match(str(field.data)):
            raise validators.ValidationError(message)
    return _number_length

class NumberLengthValidator:
    def __init__(self, min: int, max: int, message: Optional[str] = None):
        pass

class NumberLength:
    def __init__(self, min_length: int=None, max_length: int=None, message: Optional[str] = None):
        if min_length is None and max_length is None:
            raise ValueError('Either min or max must be set.')
        elif min_length is None:
            self.min = ''
            self.max = str(max_length)
        elif max_length is None:
            self.min = str(min_length)
            self.max = ''
        else:
            self.min = str(min_length)
            self.max = str(max_length)

        self.message = message

    def __call__(self, form: FlaskForm, field: Field):
        data = field.data
        pattern_string: str = r'^\d{' + self.min + ',' + self.max + '}$'
        pattern = re.compile(pattern_string)
        if pattern.match(str(data)):
            return

        if self.message is not None:
            message = self.message
        else:
            message = field.gettext(f'Field "{field.name}" must be between {self.min} and {self.max} integers long.')

        raise validators.ValidationError(message)

class UserNameValidator:
    """ Validate name in format:
        1. CapitalLetter - 1 character
        2. Any quantity of Lowercase letters
        3. Space
        4. CapitalLetter - 1 character
        5. Point
        6. CapitalLetter - 1 character
        7. Point

        + as a parameter min length, by default = 6 characters
        """
    def __init__(self,min_length: int = 6, message: Optional[str] = None):
        self.min_length = min_length
        if message is None:
            self.message = f'Name should be not less than {min_length} and in format: Aaaa A.A.'
        else:
            self.message = message

    def __call__(self, form: FlaskForm, field: Field):
        data = field.data
        pattern: str = r'^[A-ZА-Я][a-zA-Zа-яА-Я]+ [A-ZА-Я]\.[A-ZА-Я]\.$'

        if len(data) >= self.min_length and re.match(pattern, data):
            return
        else:
            raise validators.ValidationError(self.message)
