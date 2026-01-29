import os
import sys

cwd: str = os.getcwd()
module_root_path: str = cwd[:cwd.index('module')]
task_root_path = os.path.join(module_root_path, 'module_03_ci_culture_beginning', 'homework', 'hw4')
tests_task_root_path = os.path.join(task_root_path, 'tests')

sys.path.append(task_root_path)
sys.path.append(tests_task_root_path)
