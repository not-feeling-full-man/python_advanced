import subprocess
import shlex
from pydantic import BaseModel,Field
from datetime import datetime, time

class ProcessRecord(BaseModel):
    """
    Class to describe single process
    """
    id: int = Field(..., description="Process ID")
    tty: str = Field(..., description="Process TTY")
    run_time: time = Field(..., description="Process Run Time")
    cmd: str = Field(..., description="Process Command")

def main():
    process_list: list[ProcessRecord] = []
    command = 'ps -A'
    protected_command = shlex.split(command)
    command_execution = subprocess.run(
        protected_command,
        capture_output=True,
        text=True)
    return_text = command_execution.stdout
    # print(return_text)
    l1: list[str] = return_text.split('\n')

    if not l1:
        print('No process found')
        return

    print(l1)


    for record in l1[1:]:
        if record:
            l2 = record.split()
            dt_object: time = datetime.strptime(l2[2], '%H:%M:%S').time()

            current_record = {'id': l2[0],
                              'tty': l2[1],
                              'run_time': dt_object,
                              'cmd': l2[3]}
            process_list.append(ProcessRecord(**current_record))

    for record in process_list:
        print(record.model_dump_json(indent=2))

    count_processed: int = len(process_list[1:])

    print(f'Total number of processes: {count_processed}')


if __name__ == '__main__':
    main()