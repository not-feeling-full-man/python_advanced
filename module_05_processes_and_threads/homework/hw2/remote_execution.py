"""
Напишите эндпоинт, который принимает на вход код на Python (строка)
и тайм-аут в секундах (положительное число не больше 30).
Пользователю возвращается результат работы программы, а если время, отведённое на выполнение кода, истекло,
то процесс завершается, после чего отправляется сообщение о том, что исполнение кода не уложилось в данное время.
"""
import os
import subprocess
import signal
from datetime import datetime
from flask import Flask, render_template, request
from flask_wtf import FlaskForm
from wtforms import IntegerField, TextAreaField, validators
from wtforms.fields.simple import SubmitField




app = Flask(__name__)


class CodeForm(FlaskForm):
    code = TextAreaField(label='Python Code', validators=[validators.DataRequired(message='Code is required')],
                         render_kw={'rows': 10, 'cols': 50})
    timeout = IntegerField(label='Timeout(1-30 sec)',
                           default=1,
                           validators=[validators.DataRequired(message='Wrong timeout value'),
                           validators.NumberRange(min=1, max=30)]
                            )
    #submit_button = SubmitField(label='Run Code')


def run_python_code_in_subprocess_popen(code: str, timeout: int) -> tuple[str, str]:
    """
        Run python code in subprocess.Popen. To terminate subprocess use os.killpg() as shell=True starts two processes.
        In case of timeout, kill whole group of processes.
        Process two types of errors: by timeout and by Exception.
    :param code: Any code entered by user
    :param timeout: timeout in seconds for execution
    :return: tuple of stdout and stderr
    """

    cmd: str = f'prlimit --nproc=1:1 python -c "{code}"'
    stdout = f'Running code: {cmd}\n\nExecution: \n'
    stderr = ''
    try:
        proc = subprocess.Popen(cmd,
                          shell=True,
                          stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE,
                          text=True,
                          preexec_fn=os.setsid)
        zstdout, zstderr = proc.communicate(timeout=timeout)
        stdout = stdout + f' {zstdout}'
        stderr = stderr + f' {zstderr}'
    except subprocess.TimeoutExpired as exc:

        # As shell=True starts two processes, we need to kill whole group instead of just one. proc.kill() doesn't work
        os.killpg(proc.pid, signal.SIGTERM)

        zstdout, zstderr = proc.communicate()
        stdout = stdout + f' {zstdout}'
        stderr = stderr + f' {zstderr}'

        stdout = stdout + (f'{datetime.now().strftime("%H:%M:%S")}>>> Timeout {timeout} sec expired. Process killed.\n'
                           f'STDOUT: {exc.stdout}\n'
                           f'STDERR: {exc.stderr}\n')
        return stdout, stderr

    except Exception as exc:
        os.killpg(proc.pid, signal.SIGTERM)

        zstdout, zstderr = proc.communicate()
        stdout = stdout + f' {zstdout}'
        stderr = f'Error: {exc}\n' + stderr + f' {zstderr}'
        return stdout, stderr

    else:
        return stdout, stderr


@app.route('/', methods=['GET', 'POST'])
def run_code():
    form = CodeForm()
    result_outstr: str = f'OUTSTR: ...'
    result_errstr: str = f'ERRSTR: ...'

    if form.validate_on_submit() and request.method == 'POST':
        code: str = form.code.data
        timeout: int = form.timeout.data

        result_outstr, result_errstr = run_python_code_in_subprocess_popen(code=code, timeout=timeout)

        return render_template('index.html',
                                form=form,
                                title='Run Python Code',
                                result_outstr = result_outstr,
                                result_errstr = result_errstr), 200
    elif request.method == 'POST':
        return render_template('index.html', form=form, title='Run Python Code',
                                   result_outstr=result_outstr,
                                   result_errstr=str(form.errors)), 400

    return render_template('index.html', form=form, title='Run Python Code',
                           result_outstr=result_outstr,
                           result_errstr=result_errstr), 200


if __name__ == '__main__':
    app.config['WTF_CSRF_ENABLED'] = False
    app.run(debug=True)
