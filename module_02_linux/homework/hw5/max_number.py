"""
Реализуйте endpoint, начинающийся с /max_number, в который можно передать список чисел, разделённых слешем /.
Endpoint должен вернуть текст «Максимальное переданное число {number}»,
где number — выделенное курсивом наибольшее из переданных чисел.

Примеры:

/max_number/10/2/9/1
Максимальное число: 10

/max_number/1/1/1/1/1/1/1/2
Максимальное число: 2

"""
from typing import List, Any
from flask import Flask

app = Flask(__name__)


def find_max_from_input(inpdata: str) -> bool | float | int:
    try:
        data_list: List[Any] = inpdata.split('/')
    except ValueError as exc:
        print(f'Can`t split data {inpdata} to List. Error: {exc}')
        return False
    except Exception as exc:
        print(f'Unspecified error during split: {exc}')
        return False

    max_numb = 0

    for i in range(len(data_list)):
        try:
            z_fig: float = float(data_list[i])
        except ValueError as exc:
            print(f'Can`t convert {data_list[i]} to figure. Skip. Error: {exc}')
        except Exception as exc:
            print(f'Unspecified error during conversion {data_list[i]} to figure. Skip. Error: {exc}')
        else:
            max_numb = z_fig if z_fig > max_numb else max_numb

    max_numb = int(max_numb) if (max_numb - int(max_numb)) == 0 else max_numb

    return max_numb


@app.route("/max_number/<path:numbers>")
def max_number(numbers) -> str:
    result = find_max_from_input(numbers)
    if result:
        outp_str: str = f'Max number: <i>{result}</i>'
    else:
        outp_str: str = f'No numbers at input string: <i>{numbers}</i>'
    return outp_str


if __name__ == "__main__":
    app.run(debug=True)
