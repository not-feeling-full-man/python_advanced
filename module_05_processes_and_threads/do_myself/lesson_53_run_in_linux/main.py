import flask

app = flask.Flask(__name__)

@app.endpoint('/test')
def test_endpoint():
    return 'Test endpoint was called'

@app.route('/')
def index():
    print('stdout')
    return 'Hello!'


if __name__ == '__main__':
    app.run()