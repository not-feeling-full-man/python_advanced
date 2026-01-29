import json
from typing import Dict, Any, List
import re


class ProjectParams:
    """
    Class to store project parameters.
    Load parameters from json file parameters.json
    Dictionary with loaded parameters left in memory to update it later for page counter and save it to file
    """
    __json_file_with_params: str = 'parameters.json'

    def __init__(self) -> None:

        with open(file=self.__json_file_with_params, mode='rb') as jfile:
            self.__param_dict: Dict[str, Any] = json.load(jfile)

        self.cars_list: List[str] = self.__param_dict['cars']
        self.cats_list: List[str] = self.__param_dict['cats']
        self.file_with_words: str = self.__param_dict['file_for_random_word']
        self.words_list: List[str] = list()
        self.__words_loaded: bool = False
        self.page_counter: int = self.__param_dict['page_visit_counter']


    def load_words_from_file(self) -> None:
        """
        Load all words from file war_and_peace.txt into self.word_list == into memory.
        Works only once, after successful load self.__words_loaded became True
        Words load to list only after first access to /get_random_word page
        No need to care about folders, as it is a project with root folder - .....module_01_flask/homework
        """
        if self.__words_loaded:
            return

        re_pattern: str = r'\b\S+\b'
        try:
            with open(self.file_with_words, mode='r', encoding='utf-8') as file:
                text: str = file.read()
                self.words_list = re.findall(pattern=re_pattern, string=text)
        except IOError as exc:
            print(f'Can`t read from file. Error: {exc}')
            return
        except Exception as exc:
            print(f'Unspecified error: {exc}')
            return
        else:
            self.__words_loaded = True

    def update_counter(self) -> None:
        """
        Update page visit counter at self.page_counter and update value at json file(parameters.json)
            to continue counter after "server" restart. Depend on target - parameter could be excluded from json
        :return: None
        """
        self.page_counter += 1
        self.__param_dict['page_visit_counter'] = self.page_counter
        with open(file=self.__json_file_with_params, mode='w', encoding='utf-8') as jfile:
            json.dump(obj=self.__param_dict, fp=jfile, indent=4, ensure_ascii=False)

def main() -> None:
    pass

if __name__ == '__main__':
    main()

pr_params = ProjectParams()