import unittest

from social_age import get_social_status


class TestSocialAge(unittest.TestCase):
    def test_can_get_child_age(self):
        age = 8
        expected_res = 'ребенок'
        function_res = get_social_status(age)
        self.assertEqual(expected_res, function_res)

    def test_cannot_pass_str_as_age(self):
        age = 'old'
        with self.assertRaises(ValueError):
            get_social_status(age)

    def test_can_get_youth(self):
        age = 15
        expected_res = 'подросток'
        function_res= get_social_status(age)
        self.assertEqual(expected_res, function_res)

    def test_can_get_adult(self):
        age = 18
        expected_res = 'взрослый'
        function_res= get_social_status(age)
        self.assertEqual(expected_res, function_res)

    def test_can_get_old(self):
        age = 50
        expected_res = 'пожилой'
        function_res= get_social_status(age)
        self.assertEqual(expected_res, function_res)

    def test_can_get_pension(self):
        age = 65
        expected_res = 'пенсионер'
        function_res= get_social_status(age)
        self.assertEqual(expected_res, function_res)

    def test_negative(self):
        age = -1
        with self.assertRaises(ValueError):
            get_social_status(age)

    def test_ne(self):
        age = -1
        with self.assertRaises(ValueError):
            get_social_status(age)
