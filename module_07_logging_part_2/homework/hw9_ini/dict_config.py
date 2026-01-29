# TODO переписать реализацию ini-файла в формате dict-конфигурации.

from pathlib import Path
from typing import Optional, Dict, Any
import logging.config



def parse_values(inp_str: str) -> Optional[Dict[str, Any]]:
    """
        Parse a key-value pair from a string
        in case 'handlers' or 'keys' in value - return values as a list
        params:
            inp_str: str - string containing key-value pair
            returns: dictionary with key-value pair or None if no valid pair found
    """
    if '=' in inp_str:
        key, _, value = inp_str.partition('=')
    elif ':' in inp_str:
        key, _, value = inp_str.partition(':')
    else:
        # ignore values without key-value pairs
        return None
    key = key.strip()
    value = value.strip()

    try:
        # try to convert to integer
        value = int(value)
    except ValueError:
        pass

    # convert 'True'/'False' strings to boolean values
    if value == 'False':
        value = False
    elif value == 'True':
        value = True

    # special processing for 'handlers' and 'keys' to convert values into lists
    if key.lower() == 'handlers' or key.lower() == 'keys':
        # process list values
        value = [item.strip() for item in value.split(',')]

    return {key: value}



def parse_ini_file(file_name: str | Path) -> Optional[Dict[str, Any]]:
    """
        Load and parse an ini file
        params:
            file_name: str | Path - path to the ini file
        returns: dictionary representation of the ini file or None if smth went wrong
    """

    # convert str to Path
    if isinstance(file_name, str):
        file_name = Path(file_name)

    # check if file exists
    if not file_name.is_file():
        return None

    # raw data dict with split by sections
    raw_data_dict: Dict[int, Any] = {}

    # Prepare template dict for logging configuration
    dict_from_ini: Dict[str, Any] = {
        'version': 1,
        'disable_existing_loggers': False,
        'formatters':{},
        'handlers': {},
        'loggers': {},
        }

    # load ini file and split it by sections.
    # Prepare dict: section(block) as key: and section name[0] and values lines as items in list
    current_block: int = 0
    try:
        with open(file=file_name, mode='r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                if line.startswith('[') and line.endswith(']'):
                    line = line[1:-1].strip()
                    current_block += 1
                    raw_data_dict[current_block] = [line]
                else:
                    raw_data_dict[current_block].append(line)
    except OSError as exc:
        print(f"OS Error while file loading: {exc}")
        return None
    except Exception as exc:
        print(f"Unspecified error during file reading: {exc}")
        return None

    # process raw_data_dict into final dictionary for logging configuration
    for current_values in raw_data_dict.values():
        # 3 root sections: formatters, handlers, loggers - they do not have subsections. insert as empty dicts
        if not '_' in current_values[0]:
            zdict = parse_values(current_values[1])
            for val in [x for x in zdict.values()][0]:
                dict_from_ini[current_values[0]].setdefault(val, {})

        # sections with valuables keys
        else:
            # split section and subsection
            section, _, subsection = current_values[0].partition('_')

            # add 's' to section name to match dict keys
            section = section.strip() + 's'
            subsection = subsection.strip()

            values_dict: dict = {}
            # combine all key-value pairs in section into one dict
            for val in current_values[1:]:
                zdict = parse_values(val)
                values_dict = values_dict | zdict

            # insert subsection dict into main dict
            dict_from_ini[section][subsection] = {**values_dict}

    return dict_from_ini

def dict_printer(zdict: dict, indent: int = 0) -> None:
    """
        Pretty print nested dictionary
    """
    for key, value in zdict.items():
        print('    ' * indent + f'{key}: ', end='')
        if isinstance(value, dict):
            print()
            dict_printer(value, indent + 1)
        else:
            print(f'{value!r}')


def main():
    ini_file_name: str = 'logging_conf.ini'
    logger_dict = parse_ini_file(ini_file_name)

    # print the parsed dictionary
    print(f'DICTIONARY FROM ORIGINAL INI FILE ({ini_file_name}):')
    dict_printer(logger_dict, indent=1)

    # As provided ini file is incorrect for logging configuration - prepared another one with correct values

    ini_file_name: str = 'logging_conf_corrected.ini'
    logger_dict = parse_ini_file(ini_file_name)

    # print the parsed dictionary
    print(f'\n\nDICTIONARY FROM CORRECTED INI FILE ({ini_file_name}):')
    dict_printer(logger_dict, indent=0)

    logging.config.dictConfig(logger_dict)
    logger = logging.getLogger('appLogger')

    logger.info(f"Logger name: {logger.name}")
    logger.debug(f"Logger level: {logger.level}")


if __name__=='__main__':
    main()