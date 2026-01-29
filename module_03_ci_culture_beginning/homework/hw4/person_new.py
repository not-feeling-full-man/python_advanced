from datetime import datetime, date

class Person:
    def __init__(self, name: str, year_of_birth: int, address: str = '') -> None:
        self.name: str = name
        self.birth_date: int = year_of_birth
        self.address: str = address

    def get_age(self) -> int:
        current_year: int = datetime.now().year
        try:
            edge: int = current_year - self.birth_date
            if edge < 0:
                raise ValueError
            elif edge > 100:
                raise ValueError
        except TypeError:
            raise TypeError
        except ValueError:
            raise ValueError('Age should be: 0 <= age <=100')
        else:
            return edge


    def get_name(self) -> str:
        return self.name

    def set_name(self, name: str) -> None:
        self.name = name

    def set_address(self, address: str) -> None:
        self.address = address

    def get_address(self) -> str:
        return self.address

    def is_homeless(self) -> bool:
        """
        returns True if address is not set, false in other case
        """
        if len(self.address.strip()) == 0:
            return True
        else:
            return False


if __name__ == '__main__':
    item: Person = Person(name='TestName', year_of_birth=date(2000, 3, 2))
    print(f'Age: {item.get_age()}')

    print(f'Homeless: {item.is_homeless()}')

    item.set_address(address='asdasda')
    print(f'Homeless: {item.is_homeless()}')
