import unittest
from random import randint, sample
from ..accounting import app, Expenses

unittest.TestLoader.sortTestMethodsUsing = None


def generate_test_storage() -> dict:
    nbr_years: tuple[int, int] = (2, 3)
    nbr_monts: tuple[int, int] = (2, 3)
    nbr_days: tuple[int, int] = (10, 20)
    costs_range: tuple[int, int] = (10, 10_000)

    test_storage = {}
    years: list[int] = sample(range(2000, 2023), randint(*nbr_years))
    for year in years:
        year_total: int = 0
        test_storage[year] = {}
        months: list[int] = sample(range(1, 13), randint(*nbr_monts))
        for month in months:
            month_total = 0
            test_storage[year][month] = {}
            days: list[int] = sample(range(1, 29), randint(*nbr_days))
            for day in days:
                costs: int = randint(*costs_range)
                month_total += costs
                test_storage[year][month][day] = costs
            test_storage[year][month]['total']: int = month_total
            year_total += month_total

    return test_storage


class AccountingTest(unittest.TestCase):
    TEST_STORAGE = generate_test_storage()
    Expenses.truncate_table()


    @classmethod
    def setUpClass(cls) -> None:
        app.config['TESTING'] = True
        app.config['DEBUG'] = False
        cls.app = app.test_client()
        AccountingTest.storage.update(AccountingTest.TEST_STORAGE)

    def setUp(self) -> None:
        self.storage.clear()
        self.storage.update(self.TEST_STORAGE)

    def _add_costs(self, year: int, month: int, day: int, number: int) -> None:
        self.TEST_STORAGE[year]['total'] += number
        self.TEST_STORAGE[year][month]['total'] += number
        self.TEST_STORAGE[year][month][day] += number

    def test_add_valid(self) -> None:
        year: int = next(iter(self.storage))
        month: int = next(iter(self.storage[year]))
        day: int = next(iter(self.storage[year][month]))
        number: int = randint(1, 999)
        url: str = f'/add/{year}{month:0>2}{day:0>2}/{number}'

        response = self.app.get(url)
        self.assertDictEqual(self.storage, self.TEST_STORAGE)



if __name__ == '__main__':

    rtr = generate_test_storage()
    for k,v in rtr.items():
        print(f'Year={k}')
        for i,j in v.items():
            print(f'\tMonth={i}')
            for m, n in j.items():
                print(f'\t\tDay={m}:N={n}')

