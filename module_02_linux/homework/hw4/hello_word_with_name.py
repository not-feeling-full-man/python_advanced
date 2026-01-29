"""
Реализуйте endpoint /hello-world/<имя>, который возвращает строку «Привет, <имя>. Хорошей пятницы!».
Вместо хорошей пятницы endpoint должен уметь желать хорошего дня недели в целом, на русском языке.

Пример запроса, сделанного в субботу:

/hello-world/Саша  →  Привет, Саша. Хорошей субботы!
"""
import sys
from datetime import datetime
from typing import List, Dict

from flask import Flask

app = Flask(__name__)


def get_week_day() -> str:
    wd_today: int = datetime.now().weekday()
    if wd_today in [0, 1, 3, 6]:
        wd_name: str = 'Хорошего ' + WD_TUPLE[wd_today]
    else:
        wd_name: str = 'Хорошей ' + WD_TUPLE[wd_today]

    return wd_name

@app.route('/hello-world/<string:username>')
def hello_world(username: str) -> str:
    out_str: str = f'Привет {username}. {get_week_day()}!'
    return out_str


if __name__ == '__main__':
    WD_TUPLE: tuple = ('Понедельника', 'Вторника', 'Среды', 'Четверга', 'Пятницы', 'Субботы', 'Воскресенья')
    WD_LIST: List[str] = ['Понедельника', 'Вторника', 'Среды', 'Четверга', 'Пятницы', 'Субботы', 'Воскресенья']
    WD_DICT: Dict[int, str] = {0:'Понедельника', 1:'Вторника', 2:'Среды',
                               3:'Четверга', 4:'Пятницы', 5:'Субботы', 6:'Воскресенья'}
    print(f'Tuple: {sys.getsizeof(WD_TUPLE)}\nList: {sys.getsizeof(WD_LIST)}\nDict: {sys.getsizeof(WD_DICT)}\n')
    app.run(debug=True)
