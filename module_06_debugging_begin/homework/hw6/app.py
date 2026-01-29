"""
Заменим сообщение "The requested URL was not found on the server" на что-то более информативное.
Например, выведем список всех доступных страниц с возможностью перехода по ним.

Создайте Flask Error Handler, который при отсутствии запрашиваемой страницы будет выводить
список всех доступных страниц на сайте с возможностью перехода на них.
"""
from typing import List, Dict, Callable
from flask import Flask, redirect, url_for, request, render_template

app = Flask(__name__, static_folder=None)

@app.route('/dogs')
def dogs():
    """ Get dogs page """
    return 'Страница с пёсиками'


@app.route('/cats')
def cats():
    """ Get cats page """
    return 'Страница с котиками'


@app.route('/cats/<int:cat_id>')
def cat_page(cat_id: int):
    """ Get cat by id """
    return f'Страница с котиком {cat_id}'


@app.route('/index')
def index():
    """ Get main page """
    return 'Главная страница'

@app.route('/login', methods=['GET', 'POST'])
def login():
    """ Test login page """
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        print(f'Name: {name}, Email: {email}')
        return f'Name: {name}, Email: {email}'
    else:
        return f'Login page'

@app.route('/submit', methods=['POST'])
def submit():
    """ Test POST submit page """
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        print(f'Name: {name}, Email: {email}')
        return f'Name: {name}, Email: {email}'
    else:
        return f'Login page'

def has_no_empty_params(rule) -> bool:
    """ Check rule: does it require arguments or not.
        We can automatically open page in browser only if no arguments or default value is hardcoded
        If endpoint(rule) required arguments and have not default values ->  return False == Skip it.
    """
    defaults = rule.defaults if rule.defaults is not None else ()
    arguments = rule.arguments if rule.arguments is not None else ()
    return len(defaults) >= len(arguments)


@app.route('/site-map')
def endpoint_site_map():
    """ Get site map """

    # List to store all endpoints
    links: List[Dict[str, str]] = []

    # scan through all rules and get only links that could be automatically opened in browser
    for rule in app.url_map.iter_rules():

        # We need only GET endpoints with no parameters or parameters with default values
        if 'GET' in rule.methods and has_no_empty_params(rule):
            # get doc string from endpoint function
            function_name: str = rule.endpoint
            function_object: Callable = globals()[function_name]
            docstring: str = function_object.__doc__ + f'(Function name: def {rule.endpoint})'

            # prepare dict for template
            zdict = {'name': rule, 'description': docstring, 'link': rule.endpoint}
            links.append(zdict)

    return render_template('site_map.html',endpoints = links)


@app.errorhandler(404)
def page_not_found(error):
    return redirect(url_for('endpoint_site_map'))

if __name__ == '__main__':
    app.run(debug=True)
