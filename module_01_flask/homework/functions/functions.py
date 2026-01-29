from datetime import datetime, timedelta



def current_time() -> str:
    """
    Return current date time in format HH:MM:SS
    :return: str - out_str
    """
    cdt: datetime = datetime.now()
    out_str:str =  datetime.strftime(cdt, format='%H:%M:%S')
    return out_str

def future_time(n_hours: int = 1) -> str:
    """
    Return current time + n_hours in future in format HH:MM:SS d-m-Y
    """
    cdt = datetime.now()
    fdt: datetime = cdt + timedelta(hours=n_hours)
    out_str: str = datetime.strftime(fdt, format='%H:%M:%S %d-%m-%Y')
    return out_str

def main() -> None:
    pass

if __name__ == '__main__':
    main()
