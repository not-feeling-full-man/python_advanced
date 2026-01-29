"""
Каждый лог содержит в себе метку времени, а значит, правильно организовав логирование,
можно отследить, сколько времени выполняется функция.

Программа, которую вы видите, по умолчанию пишет логи в stdout. Внутри неё есть функция measure_me,
в начале и в конце которой пишется "Enter measure_me" и "Leave measure_me".
Сконфигурируйте логгер, запустите программу, соберите логи и посчитайте среднее время выполнения функции measure_me.
"""

from datetime import timedelta
import random
import ast
from typing import List
from pathlib import Path

import pandas as pd
from numpy.ma.extras import average

from logger import logger, c_logger

class LogData:

    def __init__(self, log_file_path: Path, log_file_name: str) -> None:
        self.log_file_path: Path = log_file_path
        self.log_file_name_mask: str = log_file_name
        self.data: pd.DataFrame = pd.DataFrame()

        if self.__log_files_list_prepare():
            self.log_file_list: List[Path] = self.__log_files_list_prepare()
            c_logger.debug(f'Log files list length: {len(self.log_file_list)}')
        else:
            c_logger.warning(f'No Log files to process. Exit.')
            exit(f'No Log files to process')


    def __log_files_list_prepare(self) -> List[Path]:
        """
        Check folder - log files exist or not. First file always hw5.log, next one hw5.log.1->hw5.log.2 ....
        prepare list of log files to process later
        """
        file_mask: str = f'{self.log_file_name_mask}*'
        z_files_list: List[Path] = list(self.log_file_path.glob(file_mask))

        return z_files_list

    def save_data_to_file(self):
        """
        For debugging purposes. Save|Load filtered data from logs to DataFrame
        """
        self.data.to_pickle('filtered_data.pkl')

    def load_data_from_file(self):
        """
        For debugging purposes. Save|Load filtered data from logs to DataFrame
        """
        self.data = pd.read_pickle('filtered_data.pkl')

    def load_from_log_file(self) -> None:
        c_logger.debug(f'Records before insert: {self.data.shape[0]}')
        function_start_words: str = 'Enter measure_me'.lower()
        function_end_words: str = 'Leave measure_me'.lower()
        z_data_list: list = []

        for file in self.log_file_list:
            c_logger.debug(f'Loading from log file {file}')
            with open(file, 'r') as f:
                i: int = 1
                count_function_message: int = 0
                for line in f:
                    if line:
                        try:
                            z_data_dict = ast.literal_eval(line)
                            if str(z_data_dict['message']).lower() in (function_start_words, function_end_words):
                                z_data_dict['file'] = file
                                z_data_dict['line'] = i
                                z_data_list.append(z_data_dict)
                                count_function_message += 1
                        except (ValueError, SyntaxError) as ext:
                            logger.error(f'Skip line {i}. Error: {ext}')
                            i += 1
                        except Exception as ext:
                            logger.error(f'Unspecified error in line {i}. Skip. Error: {ext}')
                            i += 1
                        else:
                            i += 1
                    else:
                        logger.warning(f'Empty line {i}')
                        i += 1
                c_logger.info(f'File {file} processed {i} lines. Found {count_function_message} function call messages')

        #z_df: pd.DataFrame = pd.DataFrame(z_data_list)
        self.data = pd.DataFrame(z_data_list)

        c_logger.debug(f'Records after insert: {self.data.shape[0]}')

    def __check_missed_enterleave_pair(self):
        """
        Start/Exit not equal in following cases:
        - First record not Start.
        - Error in the middle of the log file
        - Last record not Finish.
        In case it is needed - analyze message type - Error, Warning etc., to exclude wrong data in the middle
        Here code only for cases: First message not Start, Last message not Finish,
        """
        z_first_row: pd.Series = self.data.loc[0]
        z_last_row: pd.Series = self.data.loc[self.data.index[-1]]
        if 'Enter'.lower() not in z_first_row['message'].lower():
            self.data.drop(index=0)
        elif 'Leave'.lower() not in z_last_row['message'].lower():
            self.data.drop(index=self.data.index[-1])
        else:
            #First = enter, last = leave. Check middle. Find only one possible error, no checks for several errors.
            for idx, series in self.data.iterrows():
                if idx % 2 == 0 and 'Enter'.lower() not in series['message']:
                    self.data.drop(index=idx)
                    break
                elif idx % 2 == 1 and 'Leave'.lower() not in series['message']:
                    self.data.drop(index=idx)
                    break


    def calculate_average_duration(self) -> float:

        c_logger.debug(f'DF: {self.data.to_string()}')

        self.data['time'] = pd.to_datetime(self.data['time'], format='%Y-%m-%d %H:%M:%S,%f')

        # Sort by time. In case "Start" and "Finish" at the same moment -> first see file, then line
        # File needed in case "Start"&"Finish" was at another log file but at the same time
        self.data = (self.data.sort_values(by=['time', 'file', 'line'], ascending=[True, True, True])
                     .reset_index(drop=True))

        #Check that quantity of Enter == Exits
        enters_count: int = self.data[self.data['message'].str.contains('Enter')].shape[0]
        leave_count: int = self.data[self.data['message'].str.contains('Leave')].shape[0]
        c_logger.debug(f'Q of Enters = {enters_count}')
        c_logger.debug(f'Q of Leaves = {leave_count}')

        if not enters_count == leave_count:
            c_logger.error(f'Quantity of Enters <> Leave')
            self.__check_missed_enterleave_pair()

        enter_records: pd.DataFrame = self.data[self.data['message'].str.contains('Enter')].reset_index(drop=True)
        c_logger.debug(f'Enter Records:\n{enter_records.to_string()}')

        leave_records: pd.DataFrame = self.data[self.data['message'].str.contains('Leave')].reset_index(drop=True)
        c_logger.debug(f'Enter Records:\n{leave_records.to_string()}')

        durations: pd.Series = leave_records['time'] - enter_records['time']
        c_logger.debug(f'Differences:\n{durations.to_string()}')

        average_duration: float = durations.mean()
        c_logger.debug(f'Average duration: {average_duration}')

        c_logger.info(f'Filtered log data:\n{self.data.to_string()}')

        return average_duration


def get_data_line(sz: int) -> List[int]:
    try:
        logger.debug("Enter get_data_line")
        return [random.randint(-(2 ** 31), 2 ** 31 - 1) for _ in range(sz)]
    finally:
        logger.debug("Leave get_data_line")


def measure_me(nums: List[int]) -> List[List[int]]:
    logger.debug("Enter measure_me")
    results = []
    nums.sort()

    for i in range(len(nums) - 2):
        logger.debug(f"Iteration {i}")
        left = i + 1
        right = len(nums) - 1
        target = 0 - nums[i]
        if i == 0 or nums[i] != nums[i - 1]:
            while left < right:
                s = nums[left] + nums[right]
                if s == target:
                    logger.debug(f"Found {target}")
                    results.append([nums[i], nums[left], nums[right]])
                    logger.debug(
                        f"Appended {[nums[i], nums[left], nums[right]]} to result"
                    )
                    while left < right and nums[left] == nums[left + 1]:
                        left += 1
                    while left < right and nums[right] == nums[right - 1]:
                        right -= 1
                    left += 1
                    right -= 1
                elif s < target:
                    logger.debug(f"Increment left (left, right) = {left, right}")
                    left += 1
                else:
                    logger.debug(f"Decrement right (left, right) = {left, right}")

                    right -= 1

    logger.debug("Leave measure_me")

    return results


if __name__ == "__main__":

    for it in range(15):
        data_line = get_data_line(10 ** 3)
        measure_me(data_line)

    log_data: LogData =LogData(log_file_path=Path.cwd(), log_file_name='hw5.log')
    log_data.load_from_log_file()

    # Only for debugging to avoid long log generation->loading->filtering
    #log_data.save_data_to_file()
    #log_data.load_data_from_file()

    average_function_duration:float = log_data.calculate_average_duration()
    print(f'Average duration for function Measure is: {average_function_duration}')
