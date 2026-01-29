import datetime
import random
from flask import Flask

from config.load_variables import pr_params
from functions import functions as pf

app = Flask(__name__)


@app.route('/hello_world')
def hello_world() -> str:
    out_str:str = f'Hello World!'
    return out_str


@app.route('/cars')
def cars() -> str:
    out_str: str = ', '.join(pr_params.cars_list)
    return out_str


@app.route('/cats')
def cats() -> str:
    out_str: str = random.choices(pr_params.cats_list)[0]
    return out_str


@app.route('/get_time/now')
def get_time_now() -> str:
    cur_time: str = pf.current_time()
    out_str: str = f'Current time is {cur_time}'
    return out_str


@app.route('/get_time/future')
def get_time_future() -> str:
    plus_hours: int = 13
    future_time: str = pf.future_time(n_hours=plus_hours)
    out_str: str = f'In {plus_hours} hour(s) it will be <b> {future_time} </b>'
    return out_str


@app.route('/get_random_word')
def get_random_word() -> str:
    if len(pr_params.words_list) == 0:
        pr_params.load_words_from_file()
        print(f'First time list prepare')
    else:
        print(f'List already loaded: {len(pr_params.words_list)}')

    list_len: int = len(pr_params.words_list)
    rnd_wrd_pos: int = random.randint(a=0, b=(list_len - 1))
    rnd_word: str = pr_params.words_list[rnd_wrd_pos]
    out_str: str = (f'Выбрано слово: <b>{rnd_word}</b> <br>'
                    f'Всего слов: {list_len}. Выбрано {rnd_wrd_pos} по счету слово')
    return out_str


@app.route('/counter')
def counter() -> str:
    out_str: str = f'Это {pr_params.page_counter} посещение страницы'
    pr_params.update_counter()

    return out_str


if __name__ == '__main__':
    app.run(debug=True)
