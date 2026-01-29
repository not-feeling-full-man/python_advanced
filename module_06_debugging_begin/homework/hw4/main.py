"""
Ваш коллега, применив JsonAdapter из предыдущей задачи, сохранил логи работы его сайта за сутки
в файле skillbox_json_messages.log. Помогите ему собрать следующие данные:

1. Сколько было сообщений каждого уровня за сутки.
2. В какой час было больше всего логов.
3. Сколько логов уровня CRITICAL было в период с 05:00:00 по 05:20:00.
4. Сколько сообщений содержит слово dog.
5. Какое слово чаще всего встречалось в сообщениях уровня WARNING.
"""
from typing import Dict, List
from pathlib import Path
import pandas as pd
import ast
import re

class LogData:
    def __init__(self, path: str | Path):
        if isinstance(path, str):
            path = Path(path)
        if not path.exists():
            exit(f'File {path} not found')

        self.data: pd.DataFrame = self.load_data(path)

    def __repr__(self):
        z_str: str = self.data.to_string()
        return z_str

    def load_data(self, path: Path):
        z_data_list: list = []
        with open(path, 'r') as f:
            i: int = 1
            for line in f:
                if line:
                    try:
                        z_data_dict = ast.literal_eval(line)
                        z_data_list.append(z_data_dict)
                    except (ValueError, SyntaxError) as ext:
                        print(f'Skip line {i}. Error: {ext}')
                        i += 1
                    except Exception as ext:
                        print(f'Unspecified error in line {i}. Skip. Error: {ext}')
                        i += 1
                    else:
                        i += 1
                else:
                    print(f'Empty line {i}')
                    i += 1
        z_df: pd.DataFrame = pd.DataFrame(z_data_list)

        z_df['time'] = pd.to_datetime(z_df['time'], format='%H:%M:%S')

        return z_df



def task1(data: LogData) -> Dict[str, int]:
    """
    1. Сколько было сообщений каждого уровня за сутки.
    @return: словарь вида {уровень: количество}
    """
    count_by_level = data.data.groupby('level').size().copy()
    count_by_level = count_by_level.sort_values(ascending=False)
    z_dict = count_by_level.to_dict()

    return z_dict


def task2(data: LogData) -> int:
    """
    2. В какой час было больше всего логов.
    @return: час
    """
    convert_data_to_hours = data.data['time'].dt.hour
    max_hour: int = convert_data_to_hours.groupby(convert_data_to_hours).size().idxmax()

    # Prepare series with count by hours. Just for studding...
    count_by_hours = convert_data_to_hours.groupby(convert_data_to_hours).size().sort_values(ascending=False)
    # print(f'Count by hours: {count_by_hours}')
    # print(f'Max in {count_by_hours.index[0]} hour: {count_by_hours.values[0]}')

    return max_hour


def task3(data: LogData) -> int:
    """
    3. Сколько логов уровня CRITICAL было в период с 05:00:00 по 05:20:00.
    @return: количество логов
    """

    critical_messages: pd.DataFrame = data.data[(data.data['level'] == 'CRITICAL')]
    z_df: pd.DataFrame = critical_messages[['time', 'level']].copy()
    z_df = z_df.set_index('time')
    z_df = z_df.between_time('05:00:00', '05:20:00')

    z_count: int = z_df.shape[0]

    return z_count


def task4(data: LogData) -> int:
    """
    4. Сколько сообщений содержат слово dog.
    @return: количество сообщений
    """
    z_count: int = data.data[(data.data['message'].str.contains('dog'))].shape[0]

    return z_count



def task5(data: LogData) -> str:
    """
    5. Какое слово чаще всего встречалось в сообщениях уровня WARNING.
    @return: слово
    """
    pattern = re.compile(r'\s+') #Could use just .split(' '). Just for experiments

    filtered_df: pd.DataFrame = data.data[(data.data['level'] == 'WARNING')]
    df_words: pd.DataFrame = pd.DataFrame()

    for line in filtered_df['message']:
        words: List[str] = pattern.split(line.lower())
        z_df  = pd.DataFrame({'word': words})
        df_words = pd.concat([df_words, z_df], ignore_index=True)

    # Make series with count of words
    group_by_words = df_words.groupby('word').size().copy()
    # Filter serries with max value
    most_frequent_words = group_by_words[group_by_words == group_by_words.max()]

    words_list = most_frequent_words.index.tolist()

    result: str = f'Most frequent word(s): {', '.join(words_list)}. With count: {most_frequent_words.values[0]}'

    return result


if __name__ == '__main__':
    zcwd = Path.cwd()
    log_file_path: Path = Path(zcwd).joinpath('skillbox_json_messages.log')

    log_data: LogData = LogData(log_file_path)

    tasks = (task1, task2, task3, task4, task5)
    for i, task_fun in enumerate(tasks, 1):
        task_answer = task_fun(data=log_data)
        print(f'{i}. {task_answer}')
