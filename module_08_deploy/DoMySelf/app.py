from flask import Flask
from datetime import datetime

app = Flask(__name__)

@app.route('/', methods=['GET'])
def main_endpoint():
    ct = datetime.now()
    return_str = f'Current time: {ct} <br>'
    ct_formated = ct.strftime('%Y-%m-%d %H:%M:%S')
    return_str = return_str + f'Formated time: {ct_formated} <br>'
    return return_str, 200


if __name__ == '__main__':
    app.config["WTF_CSRF_ENABLED"] = False
    app.run(debug=True)