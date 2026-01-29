"""
        !!!!!!
        RUN MAIN.PY FILE

"""
from flask import Flask, request


from db.db_operate import LogsDB


app = Flask(__name__)


@app.route('/log', methods=['POST'])
def receive_log():
    """
    Записываем полученные логи которые пришли к нам на сервер
    return: текстовое сообщение об успешной записи, статус код успешной работы

    """
    data_raw = request.form
    data_dict = data_raw.to_dict(flat=True)


    if not LogsDB.insert_record(inp_record_dict=data_dict):
        return f'Failed to insert log record', 500
    else:
        return f'Successfully inserted log record', 201


@app.route('/logs', methods=['GET'])
def logs():
    """
    Рендерим список полученных логов
    return: список логов обернутый в тег HTML <pre></pre>
    """

    try:
        records = LogsDB.select_all_records()
    except Exception as exc:
        return f'Error occurred during fetching log records: {exc}', 500


    response_str: str = '<pre>\n'
    for record in records:
        response_str += f'{record}\n'
    response_str += '</pre>'
    return response_str, 200



# TODO запустить сервер
""" RUN MAIN.PY FILE"""


LogsDB.crete_db()
app.config["WTF_CSRF_ENABLED"] = False
app.run(port=5000, debug=True)
LogsDB.session_close()