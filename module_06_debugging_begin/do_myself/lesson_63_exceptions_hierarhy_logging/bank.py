from typing import Optional
from flask import Flask
import csv

from werkzeug.exceptions import InternalServerError

app = Flask(__name__)

@app.route('/bank_api/<branch>/<int:person_id>')
def bank_api(branch:str, person_id:int):
    branch_card_file_name = f'bank_data/{branch}.csv'


    with open(branch_card_file_name, 'r') as file:
        csv_reader = csv.DictReader(file, delimiter=',')

        for record in csv_reader:
            if int(record['id']) == person_id:
                return f'\n{record['name']}\n'
        else:
            return f'No such person\n', 404

@app.errorhandler(InternalServerError)
def handle_internal_server_error(error):
    original: Optional[Exception] = getattr(error, 'original_exception', None)

    if isinstance(original, FileNotFoundError):
        print(f'\nTried to access {original.filename}. Exception: {original.strerror}\n')
    elif isinstance(original, OSError):
        print(f'\nUnable access a card. Exception: {original.strerror}\n')


    return 'Internal Server Error', 500

if __name__ == '__main__':
    app.config['DEBUG'] = True
    app.config['WTF_CSRF_ENABLED'] = False
    app.run()