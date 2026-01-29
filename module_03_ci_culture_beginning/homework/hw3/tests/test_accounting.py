import re
from random import sample, randint
from typing import Dict, Any, Tuple, List
import unittest

from flask import Flask, Response

from db.db_operate import Expenses
from accounting import app


def generate_random_values() -> Dict[Any, Any]:
    q_years_rand: Tuple[int, int] = (2, 3)
    q_monts_rand: Tuple[int, int] = (2, 5)
    q_days_rand: Tuple[int, int] = (10, 28)
    amount_rand: Tuple[int, int] = (100, 100_000)

    test_storage: Dict[Any, Any] = {}
    years_list: List[int] = sample(range(2_000, 2_024), randint(*q_years_rand))
    for year in years_list:
        current_year_total: int = 0
        test_storage[year] = {}
        months_list: List[int] = sample(range(1, 13), randint(*q_monts_rand))
        for month in months_list:
            current_month_total: int = 0
            test_storage[year][month] = {}
            days_list: List[int] = sample(range(1, 29), randint(*q_days_rand))
            for day in days_list:
                todays_amount: int = randint(*amount_rand)
                current_month_total += todays_amount
                test_storage[year][month][day] = todays_amount
            test_storage[year][month]['total']: int = current_month_total
            current_year_total += current_month_total
        test_storage[year]['total']: int = current_year_total

    return test_storage


class TestAccounting(unittest.TestCase):
    TEST_STORAGE: Dict[Any, Any] = generate_random_values()
    TEST_WRONG_DATES: Dict[str, str] = {'01': 'short data',
                        '12340133': 'not existed day',
                        '20250229': 'no february 29 in 2025',
                        '20201305': 'wrong month',
                        '2023010105': 'data too long',
                        '202011': 'no 0 in data for month and date',
                        '01012025': 'wrong format MMDDYYYY'
                        }


    @classmethod
    def setUpClass(cls):
        app.config['TESTING'] = True
        app.config['DEBUG'] = False
        cls.app: Flask = app.test_client()
        cls.Expense = Expenses
        cls.Expense.truncate_table()

    @classmethod
    def tearDownClass(cls):
        cls.Expense.truncate_table()
        cls.Expense.session_close()

# Test 1: test add response == 200
    def test_add_point(self) -> None:
        for year, months in [(y_y, y_m) for y_y, y_m in self.TEST_STORAGE.items()]:
            for month, days in [[m_m, m_d] for m_m, m_d in months.items() if m_m != 'total']:
                for day, amount in [(d_d, d_a) for d_d, d_a in days.items() if d_d != 'total']:
                    z_month: str = ('0' + str(month)) if month < 10 else str(month)
                    z_day: str = ('0' + str(day)) if day < 10 else str(day)
                    z_amount: str = str(amount)
                    zurl: str = '/add/' + str(year) + z_month + z_day + '/' + z_amount  # "/add/<date>/<int:number>"
                    with self.subTest(zurl):
                        response: Response = self.app.get(zurl)
                        self.assertEqual(200, response.status_code)

# Test 2: value in DB == sent value
    def test_check_data_in_db_after_add(self) -> None:
        """ Check that amount in DB for specific date == amount in generated dictionary for this date """
        for year, months in [(y_y, y_m) for y_y, y_m in self.TEST_STORAGE.items()]:
            for month, days in [[m_m, m_d] for m_m, m_d in months.items() if m_m != 'total']:
                for day, amount in [(d_d, d_a) for d_d, d_a in days.items() if d_d != 'total']:
                    amount_by_day_in_db = self.Expense.select_amount_by_year_month_day(inp_year=str(year),
                                                                                      inp_month=str(month),
                                                                                      inp_day=str(day))
                    with self.subTest(amount_by_day_in_db):
                        self.assertEqual(amount_by_day_in_db, amount)


    # Test 3.1 - test calculate by year
    def test_check_calculation_by_year(self) -> None:
        years_list: List[int] = [y for y in self.TEST_STORAGE.keys()]
        url_prefix: str = '/calculate/'
        re_template: re.compile = re.compile(r'Total Amount:(.*?)<')
        for year in years_list:
            year_total_test: int = self.TEST_STORAGE[year]['total']
            url: str = url_prefix + str(year)
            with self.subTest(url):
                response: Response = self.app.get(url)
                response_text: str = response.data.decode()
                response_text_list: List[Any] = re.findall(re_template, response_text)
                response_text_list = [int(item.strip()) for item in response_text_list] # convert values in list to int
                self.assertEqual(year_total_test, response_text_list[0])

    # Test 3.2 - test calculate by year by month
    def test_check_calculation_by_year_by_month(self) -> None:
        years_list: List[int] = [y for y in self.TEST_STORAGE.keys()]
        url_prefix: str = '/calculate/'
        re_template: re.compile = re.compile(r'Total Amount:(.*?)<')
        for year in years_list:
            for month, mtotal in [(m, t['total']) for m, t in
                                  [(k, v) for k, v in self.TEST_STORAGE[year].items() if k != 'total']]: # get only mnth
                url = url_prefix + str(year) + '/' + str(month)
                with self.subTest(url):
                    response: Response = self.app.get(url)
                    response_text: str = response.data.decode()
                    response_text_list: List[Any] = re.findall(re_template, response_text)
                    response_text_list = [int(item.strip()) for item in response_text_list] # convert values in list to int
                    self.assertIn(mtotal, response_text_list)

# Test 4 - correct input at add point - YYYYMMDD
    def test_check_date_format_at_add(self) -> None:
        url_prefix: str = '/add/'
        for check_date in [d for d in self.TEST_WRONG_DATES.keys()]:
            url = url_prefix + check_date + '/100'
            with self.subTest(url):
                response: Response = self.app.get(url)
                response_code: int = response.status_code
                self.assertNotEqual(200, response_code)

# Test 5  - Check empty storage
    def test_check_calculate_year_empty_storage(self) -> None:
        q_years_rand: Tuple[int, int] = (2, 3)

        # generate list of years that definitely not in TEST_STORAGE
        years_list: List[int] = sample(range(1_000, 1_200), randint(*q_years_rand))
        url_prefix: str = '/calculate/'
        for year in years_list:
            url: str = url_prefix + str(year)
            with self.subTest(url):
                response: Response = self.app.get(url)
                response_code: int = response.status_code
                self.assertNotEqual(200, response_code)
