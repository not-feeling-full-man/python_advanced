"""
Напишите GET-эндпоинт /ps, который принимает на вход аргументы командной строки,
а возвращает результат работы команды ps с этими аргументами.
Входные значения эндпоинт должен принимать в виде списка через аргумент arg.

Например, для исполнения команды ps aux запрос будет следующим:

/ps?arg=a&arg=u&arg=x
"""
import subprocess
import shlex
import platform

from flask import Flask, request

app = Flask(__name__)

def _is_posix__() -> bool:
    """ Return True if POSIX system """
    if platform.system().lower() == 'Linux'.lower() or platform.system().lower() == 'Darwin'.lower():
        return True
    return False


def execute_command(command: str, args: str) -> tuple[bool, str]:
    """ Check and execute command with arguments
        For POSIX systems do shlex.quote() for args
        """

    if args and _is_posix__():
        args = shlex.quote(args)
        command = f"{command} {args}"
    elif args:
        command = f"{command} {args}"

    # Execute command
    try:
        result = subprocess.run(
            command,
            shell=True,
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=5)
    except subprocess.CalledProcessError as exc:
        return_str: str = f'Error for command {command}:{exc.stderr}'
        return False, return_str
    except subprocess.TimeoutExpired as exc:
        return_str: str = f'Timeout expired for command {command}:{exc.stderr}'
        return False, return_str
    except subprocess.SubprocessError as exc:
        return_str: str = f'Unknown error for command {command}:{exc}'
        return False, return_str
    except Exception as exc:
        return_str: str = f'Unknown error:{exc}'
        return False, return_str
    else:
        return_str: str = result.stdout
        return True, return_str


@app.route("/ps", methods=["GET"])
def ps() -> tuple[str, int]:
    args: str = ''.join(request.args.getlist('arg'))
    result = execute_command("ps", args)
    if result[0]:
        out_str = f'<h1>Command "ps {args}" executed:</h1><br><pre>{result[1]}</pre>'
        return out_str, 200
    else:
        out_str = f'<h1>Command "ps {args}" failed:</h1><br><pre>{result[1]}</pre>'
        return out_str, 500

@app.route("/any", methods=["GET"])
def endpoint_any() -> tuple[str, int]:
    """
    Execute any command from GET parameters
    Made just for testing purposes on windows
    each arg should be separated by &arg=
    endpoint /any?cmd=ps&arg=aux
            or /any?cmd=ls&arg=-la
            or /any?cmd=systeminfo&arg=/fo&arg=list
            or /any?cmd=dir&arg=c:\
    """
    args = ' '.join(request.args.getlist('arg'))
    result = execute_command(request.args.get('cmd'), args)
    if result[0]:
        out_str = f'<h1>Command "{request.args.get("cmd")} {args}" executed:</h1><br><pre>{result[1]}</pre>'
        return out_str, 200
    else:
        out_str = f'<h1>Command "{request.args.get("cmd")} {args}" failed:</h1><br><pre>{result[1]}</pre>'
        return out_str, 500


if __name__ == "__main__":
    app.run(debug=True)
