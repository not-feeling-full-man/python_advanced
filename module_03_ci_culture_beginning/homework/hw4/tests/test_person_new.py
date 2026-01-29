import unittest
from typing import Dict, Any, List, Tuple
from itertools import permutations
from datetime import datetime

from person_new import Person

def generate_random_values() -> List:
    return_list: List[Tuple[Any, Any, Any]] = []
    possible_values_dict: Dict[Any, Any] = {'text': 'just any text',
                                        'long text': 'here is a very long text if needed',
                                        'number 1 digits': 1,
                                        'number 4 digits': 1234,
                                        'none': None
                                        }
    possible_values: List[Any]= [i for i in possible_values_dict.values()]
    return_list = [i for i in permutations(possible_values, 3)]
    return return_list

class TestPerson(unittest.TestCase):
    TEST_EXAMPLES: List[Tuple[Any, Any, Any]] = generate_random_values()
    TEST_YEAR_NOW: int = datetime.now().year
    TEST_JUST_NAME: str = 'Just Name'

    @classmethod
    def setUpClass(cls):
        cls.Person: Person = Person

    # Test 1 - init
    def test_init(self) -> None:
        """
        Test not useful. Just made for studying purposes.
        Python IGNORES TypeMismatch
            -> year_of_birth should be int only - ignored
            -> name and year_of_birth could not be empty - ignored
        """
        for t in self.TEST_EXAMPLES:
            v1, v2, v3 = t
            with self.subTest(t):
                try:
                    item: Person = self.Person(name=v1, year_of_birth=v2, address=v3)
                except:
                    self.assertTrue(False)


    # Test 2 - test method get_age
    # - should calc correctly
    # - age could not be: <0, >100, string
    def test_get_age_calc_accurate(self) -> None:
        for i in range(self.TEST_YEAR_NOW, (self.TEST_YEAR_NOW - 100), -10):
            item: Person = self.Person(name=self.TEST_JUST_NAME, year_of_birth=i)
            calc_age: int = self.TEST_YEAR_NOW - i
            with self.subTest(i):
                self.assertEqual(calc_age, item.get_age())

    # Test 2.2
    def test_get_age_not_less_zero(self) -> None:
        item: Person = self.Person(name=self.TEST_JUST_NAME, year_of_birth=(self.TEST_YEAR_NOW + 1))
        with self.assertRaises(Exception, msg='Age < 0'):
            item.get_age()

    # Test 2.3
    def test_get_age_not_bigger_100(self) -> None:
        item: Person = self.Person(name=self.TEST_JUST_NAME, year_of_birth=(self.TEST_YEAR_NOW - 101))
        with self.assertRaises(Exception,msg='Age > 100'):
            item.get_age()

    # Test 2.4
    def test_get_age_raise_error_data_missmatch(self) -> None:
        item: Person = self.Person(name=self.TEST_JUST_NAME, year_of_birth='test')
        with self.assertRaises(TypeError):
            item.get_age()

    # Test 3 - method get_name
    def test_get_name(self) -> None:
        for i in set([v[0] for v in self.TEST_EXAMPLES]):
            item: Person = self.Person(name=i, year_of_birth=self.TEST_YEAR_NOW)
            with self.subTest(i):
                self.assertEqual(i, item.get_name())

    # Test 4 - method set_name
    def test_set_name(self) -> None:
        item: Person = self.Person(name=self.TEST_JUST_NAME, year_of_birth=self.TEST_YEAR_NOW)
        for i in set([v[0] for v in self.TEST_EXAMPLES]):
            with self.subTest(i):
                item.set_name(name=i)
                self.assertEqual(i, item.get_name())

    # Test 5 - method set_name
    def test_set_address(self) -> None:
        item: Person = self.Person(name=self.TEST_JUST_NAME, year_of_birth=self.TEST_YEAR_NOW, address='Test')
        for i in set([v[2] for v in self.TEST_EXAMPLES]):
            with self.subTest(i):
                item.set_address(address=i)
                self.assertEqual(i, item.address)

    # Test 6 - method get_address
    def test_get_address(self) -> None:
        item: Person = self.Person(name=self.TEST_JUST_NAME, year_of_birth=self.TEST_YEAR_NOW, address='Test')
        for i in set([v[2] for v in self.TEST_EXAMPLES]):
            with self.subTest(i):
                item.address = i
                self.assertEqual(i, item.get_address())

    # Test 7 - method is_homeless()
    # Test 7.1 - Homeless == False
    def test_is_homeless_true(self) -> None:
        item: Person = self.Person(name=self.TEST_JUST_NAME, year_of_birth=self.TEST_YEAR_NOW, address='Test')
        self.assertFalse(item.is_homeless())

    # Test 7.2 - Homeless == True
    def test_is_homeless_false(self) -> None:
        item: Person = self.Person(name=self.TEST_JUST_NAME, year_of_birth=self.TEST_YEAR_NOW, address='')
        self.assertTrue(item.is_homeless())
