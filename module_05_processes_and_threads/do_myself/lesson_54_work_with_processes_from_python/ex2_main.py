import shlex
import subprocess
import re

"""
$ curl -i -H "Accept: application/json" -X GET
https://api.ipify.org?format=json

"""

def main():
    run_string: str = 'curl -i -H "Accept: application/json" -X GET https://api.ipify.org?format=json'
    print(run_string)
    converted_string = shlex.split(run_string)
    print(converted_string)

    return_exec = subprocess.run(converted_string, text=True, capture_output=True)
    return_str:str = return_exec.stdout
    print(return_str)


    re_pattern = re.compile(r'\{"ip":"(.*?)"\}')
    if re_pattern.search(return_str):
        my_ip = re_pattern.search(return_str).group(1)
        print(f'My IP: {my_ip}')

if __name__ == '__main__':
    main()