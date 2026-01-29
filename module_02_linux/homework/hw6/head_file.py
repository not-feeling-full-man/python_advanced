"""
Реализуйте endpoint, который показывает превью файла, принимая на вход два параметра: SIZE (int) и RELATIVE_PATH —
и возвращая первые SIZE символов файла по указанному в RELATIVE_PATH пути.

Endpoint должен вернуть страницу с двумя строками.
В первой строке будет содержаться информация о файле: его абсолютный путь и размер файла в символах,
а во второй строке — первые SIZE символов из файла:

<abs_path> <result_size><br>
<result_text>

где abs_path — написанный жирным абсолютный путь до файла;
result_text — первые SIZE символов файла;
result_size — длина result_text в символах.

Перенос строки осуществляется с помощью HTML-тега <br>.

Пример:

/head_file/8/docs/simple.txt
/home/user/module_2/docs/simple.txt 8
hello wo

/head_file/12/docs/simple.txt
/home/user/module_2/docs/simple.txt 12
hello world!
"""
from pathlib import Path
from typing import List, Any

from flask import Flask


app = Flask(__name__)

def file_process(file_path: str, read_size: int) -> List[Any]:
    try:
        with open(file=file_path, mode='r', encoding='utf-8') as z_file:
            result: str = z_file.read(read_size)
    except FileNotFoundError as exc:
        print(f'Could`t find file: {file_path}')
        out_list: List[Any] = [False, exc]
        return out_list
    except OSError as exc:
        print(f'File processing OS error: {exc.errno} {exc}')
        out_list: List[Any] = [False, exc]
        return out_list
    except Exception as exc:
        print(f'Unspecified error: {exc}')
        out_list: List[Any] = [False, exc]
        return out_list
    else:
        out_list: List[str] = [result, str(len(result))]
        return out_list


@app.route("/head_file/<int:size>/<path:relative_path>")
def head_file(size: int, relative_path: str) -> str:

    file_read: List[Any] = file_process(file_path=relative_path, read_size=size)

    if not file_read[0]:
        return f'<h3>Could`t process the file. Error: {file_read[1]}</h3>'

    absolute_path: str = str(Path(relative_path).absolute())
    out_str: str = f'Absolute Path to file : <b>{absolute_path}</b>. Returned first {file_read[1]} symbols.'
    out_str += f'<br> Here is the text: <i>{file_read[0]}</i>'

    return out_str


if __name__ == "__main__":
    app.run(debug=True, port=5000)
