import unittest
from typing import Dict, Any
from ..decrypt import decrypt



class TestDecrypt(unittest.TestCase):
    TEST_VALUES: Dict[Any, Any] = \
        {1:
             {"абра-кадабра.": 'абра-кадабра',
              ".": ''},
         2:
             {'абраа..-кадабра': 'абра-кадабра',
              'абраа..-.кадабра': 'абра-кадабра',
              'абра--..кадабра': 'абра-кадабра',
              'абрау...-кадабра': 'абра-кадабра',
              'абра........': '',
              'абр......a.': 'a',
              '1..2.3': '23',
              '1.......................': ''
              }
        }
    def setUp(self) -> None:
        self.decrypt = decrypt

    def test_one_point(self) -> None:
        item: Dict[Any, Any] = self.TEST_VALUES[1]
        for k, v in [[k,v] for k,v in item.items()]:
            with self.subTest('Test for:', k=k):
                response: str = self.decrypt(k)
                self.assertEqual(response, item[k])

    def test_two_points(self) -> None:
        item: Dict[Any, Any] = self.TEST_VALUES[2]
        for k, v in [[k,v] for k,v in item.items()]:
            with self.subTest('Test for:', k=k):
                response: str = self.decrypt(k)
                self.assertEqual(response, item[k])