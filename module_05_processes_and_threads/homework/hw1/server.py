"""
Процесс, который займет порт 5000
"""
import sys
from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    page_text = 'Just a blank page'
    return page_text, 200



if __name__ == '__main__':
    if len(sys.argv) > 1:
        port_number: int = int(sys.argv[1])
    else:
        port_number: int = 5000

    app.run(debug=True, port=port_number)
