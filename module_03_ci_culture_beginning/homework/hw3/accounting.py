"""
Реализуйте приложение для учёта финансов, умеющее запоминать, сколько денег было потрачено за день,
а также показывать затраты за отдельный месяц и за целый год.

В программе должно быть три endpoints:

/add/<date>/<int:number> — сохранение информации о совершённой в рублях трате за какой-то день;
/calculate/<int:year> — получение суммарных трат за указанный год;
/calculate/<int:year>/<int:month> — получение суммарных трат за указанные год и месяц.

Дата для /add/ передаётся в формате YYYYMMDD, где YYYY — год, MM — месяц (от 1 до 12), DD — число (от 01 до 31).
Гарантируется, что переданная дата имеет такой формат и она корректна (никаких 31 февраля).
"""

from typing import Dict, Any, List
from datetime import datetime

from flask import Flask, render_template, request, url_for, redirect

from db.db_operate import Expenses


app = Flask(__name__)


def convert_to_date_from_format_yyyymmdd(inp_str: str):

    # as function datetime.strptime converts from short variant YYYYxx -> YYYY m d - need additional check
    if len(inp_str) != 8:
        #print(f'Wrong input date length. Should be 8 digits: {inp_str}') # == save to log ...
        return False

    try:
        converted_date: datetime.date = datetime.strptime(inp_str, '%Y%m%d').date()
    except ValueError as exc:
        #print(f'Coudn`t convert {inp_str} to Date. Error: {exc}') # == save to log ...
        return False
    except Exception as exc:
        #print(f'Unspecified error - coudn`t convert {inp_str} to Date. Error: {exc}') # == save to log ....
        return False
    else:
        return converted_date


@app.route("/add/<date>/<int:number>")
def add(date: str, number: int):
    """
    Add amount for specific date to DB
    """

    # <date> is a valid date
    inp_date: datetime.date = convert_to_date_from_format_yyyymmdd(date)
    if not inp_date:
        return render_template('wrong_data.html'), 400

    # prepare record and insert it to DB
    record_to_add = Expenses(date=inp_date, amount=number)

    # successful insert control
    if Expenses.insert_record(record=record_to_add):
        rows: int = Expenses.count_records()
        response: List[str] = ['New data successfully added to DB.',
                               f'In Total {rows} records in DB.']
    else:
        rows: int = Expenses.count_records()
        response: List[str] = ['Data was not added to DB.',
                               f'In Total {rows} records in DB.']
    # Generate web page
    return render_template('add_record.html', response=response), 200


@app.route("/calculate/<int:inp_year>/<int:inp_month>")
def calculate_month(inp_year: int, inp_month: int):
    # do not write code twice. Just ping to calculate_year
    return calculate_year(inp_year=inp_year, inp_month=inp_month)


@app.route("/calculate/<int:inp_year>")
def calculate_year(inp_year: int, inp_month: int = 0):
    # Just for information at web page
    if inp_month == 0:
        return_date: str = f'Info for year {str(inp_year)}'
    else:
        return_date: str = f'Info for year {str(inp_year)} month {str(inp_month)}'

    # get data from DB
    data_from_db: Dict[Any, Any] = Expenses.select_sum_by_year_month(inp_year=inp_year, inp_month=inp_month)
    if data_from_db['Total'] is None:
        return 'No data', 202
    out_str: str = ''
    # generate output string for web page. First try - probably should be a better way to print table
    for k, v in data_from_db.items():
        if k == 'Total':
            continue
        out_str += '{z1:^7}\t{z2:^15}\t{z3:^10}\n'.format(z1=k,
                                                          z2=datetime.strftime(v['date'], '%Y-%m-%d'),
                                                          z3=v['amount'])

    return render_template('get_data.html',
                           return_total=data_from_db['Total'],
                           return_date=return_date,
                           return_data=out_str)


# Just generate random records in DB
@app.route("/generate", methods=['POST', 'GET'])
def generate_records():
    if request.method == 'POST':
        gen_n_records: int = int(request.form['rq'])
        Expenses.generate_random_values(inp_number=gen_n_records)
        return redirect(url_for('generate_records')) # not sure about this. must be a better way ?
    else:
        rows: int = Expenses.count_records()
        out_str: str = f'Total records in DB: {rows}'
        return render_template('generate_records.html', response = out_str)

@app.errorhandler(404)
def page_not_found(ex):
    return render_template('404.html'), 404


if __name__ == "__main__":
    Expenses.truncate_table()
    app.run(debug=True)
