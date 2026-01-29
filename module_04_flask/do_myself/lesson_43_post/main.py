from flask import Flask, request
from typing import Callable, Any, List, Dict
from functools import wraps
from time import time
import json
from urllib.parse import unquote_plus


def decorator_timer(func: Callable) -> Callable:

    @wraps(func)
    def wrapper_timer(*args, **kwargs) -> Any:
        time_start: time = time()
        result = func(*args, **kwargs)
        time_end: time = time()
        time_diff = time_end - time_start
        return result, time_diff
    return wrapper_timer

app = Flask(__name__)

GLOBAL_COUNTER: int = 1_000_000

def get_step_recursion(inp_list: List[int], i: int, j: int) -> int:
    if i == j or inp_list[i] < inp_list[j]:
        return i

    i += 1
    j -= 1
    step: int = get_step_recursion(inp_list=inp_list, i=i, j=j)
    return step

@decorator_timer
def calc_step_min(inp_list: List[int]) -> int:
    step: int = 0
    for _ in range(GLOBAL_COUNTER):
        min_index: int = inp_list.index(min(inp_list))
        step = len(inp_list) - min_index
    return step


@decorator_timer
def calc_from_two_sides(inp_list: List[int]) -> int:
    step: int = 0
    for _ in range(GLOBAL_COUNTER):
        step:int = len(inp_list) - get_step_recursion(inp_list=inp_list, i=0, j=(len(inp_list) - 1))
    return step


@app.route(rule='/sum', methods=['POST'])
def endpoint_sum():
    array1 = request.form.getlist('array1', type=int)
    array2 = request.form.getlist('array2', type=int)

    result = ','.join(str(a1+a2) for (a1, a2) in zip(array1, array2))

    return_str: str = f'Array of sums is [{result}]'

    return return_str

@app.route(rule='/sum2', methods=['POST'])
def endpoint_sum2():
    """
    Postman - x-www-form-urlencoded
    """
    form_data = request.get_data(as_text=True)
    request_data = unquote_plus(form_data)

    arrays = {}
    for encoded_chunk in request_data.split('&'):
        k, v = encoded_chunk.split('=')
        arrays[k] = [int(i) for i in v.split(',')]

    result_str = 'Result is: [' + ','.join(
            str(a1 + a2) for a1, a2 in zip(arrays['array1'], arrays['array2'])
            ) + ']'

    print(f'form_data: {form_data}')
    print(f'request_data: {request_data}')
    print(f'arrays: {arrays}')
    print(f'result_str: {result_str}')

    return result_str

@app.route(rule='/sum3', methods=['POST'])
def endpoint_sum3_json():
    """
    Postman - raw format - JSON
    {"array1" : [1,2,3], "array2": [1,1,1]}
    """
    form_data = request.get_data(as_text=True)
    data_object = json.loads(form_data)

    result_str = 'Result is: [' + ','.join(
            str(a1 + a2) for a1, a2 in zip(data_object['array1'], data_object['array2'])
            ) + ']'

    return result_str


@app.route(rule='/sdvig', methods=['POST'])
def endpoint_sdvig():
    form_data = request.get_data(as_text=True)
    data_object: Dict[int, List[int]] = json.loads(form_data)
    str_out: str = ''

    for k in data_object.keys():
        current_list: List[int] = data_object[k]
        str_out += f'List {current_list}, iterations: {GLOBAL_COUNTER}\n'
        find_by_min: tuple[Any] = calc_step_min(inp_list=current_list)
        find_by_recursion: tuple[Any] = calc_from_two_sides(inp_list=current_list)

        str_out += f'\tCalc by min. Result={find_by_min[0]}, time={find_by_min[1]}\n'
        str_out += f'\tCalc by recursion. Result={find_by_recursion[0]}, time={find_by_recursion[1]}'
        str_out += '\n\n'

    return str_out



if __name__ == '__main__':
    app.run(debug=True)