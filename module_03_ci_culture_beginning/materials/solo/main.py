from typing import List

import flask
from flask import Flask

app = Flask(__name__)

def try_int(z_str: str) -> bool:
    try:
        int(z_str)
    except ValueError:
        return False
    else:
        return True


def try_float(z_str: str) -> bool:
    try:
        float(z_str)
    except ValueError:
        return False
    else:
        return True


@app.route('/<path:inp_str>')
def get_inp_str(inp_str: str) -> str:
    inp_list: List[str] = inp_str.split('/')
    out_str: str = ''
    for elem in inp_list:
        if try_int(elem):
            out_str += f'Elem <b>{elem}</b>: Integer'
        elif try_float(elem):
            out_str += f'Elem <b>{elem}</b>: Float'
        else:
            out_str += f'Elem <b>{elem}</b>: String'
        out_str += '<br>'

    return out_str

@app.route('/')
def empty_string():
    return 'Empty string'


if __name__ == '__main__':

    app.run(debug=True, port=5555)
