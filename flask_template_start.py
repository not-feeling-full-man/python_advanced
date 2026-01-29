from flask import Flask, request

app = Flask(__name__)

@app.route(rule='/', methods=['POST'])
def endpoint_main() -> tuple[str, int]:
    form_data: request = request.get_data(as_text=True)

    result_str: str = f'Form date: {form_data}'

    return result_str, 200

if __name__ == '__main__':

    app.run(debug=True)
