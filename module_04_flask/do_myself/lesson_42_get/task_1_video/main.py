from typing import List, Optional
from datetime import datetime, date
from flask import Flask, request, jsonify
from bisect import bisect_left
from itertools import product
import re


app = Flask(__name__)

def check_date(inp_str: str) -> bool:
    """
    Checks if a string represents a valid date in YYYYMMDD format.
    Args:
        inp_str: The string to check.
    Returns:
        True if the string is a valid date, False otherwise.
    """
    # Regular expression to check the format
    pattern = r"^\d{4}(0[1-9]|1[0-2])(0[1-9]|[12]\d|3[01])$"

    if not re.match(pattern, inp_str):
        return False  # Not in the correct format
    try:
        # Attempt to parse the date string
        dt: datetime.date = datetime.strptime(inp_str, "%Y%m%d").date()
        print(f'cdt = {dt}')
        if dt > datetime.now().date():
            raise ValueError
    except ValueError:
        return False  # Invalid date (e.g., February 30, or date in future)
    else:
        return True  # Valid date

def check_two_dates(inp_date_from: str, inp_date_to: str) -> bool:
    """
    Check that both dates are dates in format YYYYMMDD and date_from <= date_to
    :param inp_date_from:
        _from string to check
    :param inp_date_to:
        _to string to check
    :return:
        False if one of the strings not date or _from > _to
    """
    print(f'Check 1: {check_date(inp_date_from)}')
    print(f'Check 2: {check_date(inp_date_to)}')
    if not check_date(inp_date_from) or not check_date(inp_date_to):
        # not correct date
        return False

    dt_from: datetime.date = datetime.strptime(inp_date_from, '%Y%m%d')

    dr_to: datetime.date =   datetime.strptime(inp_date_to, '%Y%m%d')
    print(f'From {dt_from.date()}, To {dr_to.date()}')

    # check _to > _from
    if dt_from > dr_to:
        return False
    else:
        return True

def check_is_integer_and_greater_0(inp_number: str) -> bool:
    try:
        if int(inp_number) > 0:
            return True
        else:
            return False
    except ValueError:
        return False
    except Exception:
        return False

def check_phone_prefix(inp_phone_prefix: str) -> bool:
    pattern = re.compile(r'[0-9]{3}\*')
    if not re.match(pattern=pattern, string=inp_phone_prefix):
        return False
    else:
        return True

def take_closest(myList: list, myNumber: int) -> int:
    """
    Assumes myList is sorted. Returns closest value to myNumber.

    If two numbers are equally close, return the smallest number.
    """
    pos = bisect_left(myList, myNumber)
    if pos == 0:
        return myList[0]
    if pos == len(myList):
        return myList[-1]
    before = myList[pos - 1]
    after = myList[pos]
    if after - myNumber < myNumber - before:
        return after
    else:
        return before


@app.route('/search/', methods=['GET'])
def endpoint_search():
    cell_tower_ids: List[int] = request.args.getlist('cell_tower_id', type=int)
    if not cell_tower_ids:
        return f'You must specify at least one cell_tower_id', 400
    elif not all([check_is_integer_and_greater_0(str(x)) for x in cell_tower_ids]):
        return f'cell_tower_id should be int amd > 0', 400

    phone_prefixes: List[str] = request.args.getlist('phone_prefix')
    if phone_prefixes and not all([check_phone_prefix(x) for x in phone_prefixes]):
        return f'phone_prefix should contain 3 digits and *, like 333*', 400
    elif phone_prefixes and len(phone_prefixes) > 10:
        return f'Max 10 phone_prefix could be provided', 400

    protocol: List[str] = request.args.getlist('protocol')
    if protocol and not all([x in ['2G', '3G', '4G'] for x in protocol]):
        return f'protocol could be only from list 2G, 3G, 4G ', 400

    signal_level: Optional[float] = request.args.get('signal_level', type=float, default=None)

    date_from: Optional[datetime.date] = request.args.get('date_from', type=str)
    date_to: Optional[datetime.date] = request.args.get('date_to', type=str)
    if date_from and date_to and not check_two_dates(inp_date_from=date_from, inp_date_to=date_to):
        return (f'Wrong date. Should be date_from and date_to in format YYYYMMDD, '
                f'date_from <= date_to, date could not be in future'), 400

    return_str: str = (f'Search for {cell_tower_ids} cell towers. Search criteria: <br>'
                       f'phone_prefixes: {phone_prefixes} <br>'
                       f'protocols: {protocol} <br>'
                       f'signal_level: {signal_level} <br>'
                       f'DateFrom: {date_from}, DateTo: {date_to}')

    return return_str

@app.route(rule='/list_1/', methods=['GET'])
def endpoint_list_1():
    inp_list: List[int] = request.args.getlist('list', type=int)
    return_str: str = f'Input List: {inp_list}<br>'

    multiplication: int = 1
    for x in inp_list:
        multiplication = multiplication * x
    return_str += f'Multiplication = {multiplication}<br>'

    summ_all: int = sum(inp_list)
    return_str += f'Summ of all elements = {summ_all}'

    return return_str, 200


@app.route('/list_2/', methods=['GET'])
def endpoint_list_2():
    try:
        # Получаем массивы из параметров запроса
        array_a = request.args.get('A')
        array_b = request.args.get('B')
        print(f'array_a: {array_a}')
        print(f'array_b: {array_b}')

        # Проверяем, что параметры переданы
        if not array_a or not array_b:
            return jsonify({'error': 'Необходимо передать оба массива A и B'}), 400

        # Преобразуем строки в списки чисел
        try:
            array_a = list(map(int, array_a.split(',')))
            array_b = list(map(int, array_b.split(',')))
        except ValueError:
            return jsonify({'error': 'Массивы должны содержать только числа'}), 400
        print(f'array_a: {array_a}')
        print(f'array_b: {array_b}')
        # Генерируем все возможные комбинации
        combinations = [
            {'a': a, 'b': b}
            for a, b in product(array_a, array_b)
        ]

        return jsonify({'combinations': combinations})

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route(rule='/list_3/', methods=['GET'])
def endpoint_list_3():
    """
    Реализуйте flask endpoint, принимающий на вход отсортированный массив A и число X, и возвращающий
    число из массива A, максимально близкое к числу X.
    :return:
    """
    inp_list: List[int] = request.args.getlist('list', type=int)
    inp_value: int = request.args.get('value', type=int)

    return_str: str = f'Input List: {inp_list}<br>Value:{inp_value}<br>'
    inp_list.sort()
    closest_value: int = take_closest(myList=inp_list, myNumber=inp_value)
    return_str += f'Closest value is {closest_value}'

    return return_str, 200


if __name__ == '__main__':
    app.run(debug=True)

    # http://127.0.0.1:5000/search/?cell_tower_id=1&cell_tower_id=2&cell_tower_id=3&phone_prefix=999*&phone_prefix=921*&signal_level=-100
    # http://127.0.0.1:5000/search/?cell_tower_id=1&cell_tower_id=2&cell_tower_id=3&phone_prefix=999*&phone_prefix=921*&signal_level=-100&date_from=20250201&date_to=20250402