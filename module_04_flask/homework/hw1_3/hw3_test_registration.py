"""
Для каждого поля и валидатора в эндпоинте /registration напишите юнит-тест,
который проверит корректность работы валидатора. Таким образом, нужно проверить, что существуют наборы данных,
которые проходят валидацию, и такие, которые валидацию не проходят.
"""
from  random import randint
import itertools
import unittest
from hw1_registration import app
from typing import List, Dict, Any


class RegistrationTestCase(unittest.TestCase):

    FIELDS: List[str] = ['email', 'phone', 'phone2', 'phone3', 'name', 'address', 'index', 'test']

    CORRECT_DATA_EMAIL: List[str] = ['example@mail.ru', 'a@a.ru', 'a.b@a.ru', 'a@a.b.ru', 'a-a@a.ru']
    CORRECT_DATA_PHONE: List[int] = [1234567890, 7778889991]
    CORRECT_DATA_PHONE2: List[int] = [4567890123, 3335556667]
    CORRECT_DATA_PHONE3: List[int] = [1023456789, 2224447778]
    CORRECT_DATA_NAME: List[str] = ['Aaaa A.A.', 'Mnemonic K.R.']
    CORRECT_DATA_ADDRESS: List[str] = ['Just address']
    CORRECT_DATA_INDEX: List[int] = [123456]
    CORRECT_DATA_TEST: List[Any] = ['0123456789', 1234567890]
    # Prepare correct data for all possible combinations
    CORRECT_DATA: List[list] = [CORRECT_DATA_EMAIL, CORRECT_DATA_PHONE, CORRECT_DATA_PHONE2,
                    CORRECT_DATA_PHONE3, CORRECT_DATA_NAME, CORRECT_DATA_ADDRESS,
                    CORRECT_DATA_INDEX, CORRECT_DATA_TEST]
    CORRECT_DATA_COLLECTION: Dict[str, Any] = dict(zip(FIELDS, list(zip(*CORRECT_DATA))[0]))


    INCORRECT_DATA_EMAIL: List[Any] = ['example.com', 'example@', '@mail.ru', 'a@.ru','sdf dfs@sdf.ru','a@a@a.ru']
    INCORRECT_DATA_PHONE: List[Any] = [123456789, 12345678901,'123456']
    INCORRECT_DATA_PHONE2: List[Any] = [123456789, 12345678901, '123456']
    INCORRECT_DATA_PHONE3: List[Any] = [123456789, 12345678901, '123456']
    INCORRECT_DATA_NAME: List[Any] = ['Name', 'Name Surname', 'Name Surname Name']
    INCORRECT_DATA_INDEX: List[Any] = [12345, 1234567, 'asd']
    INCORRECT_DATA_TEST: List[Any] = ['012345678', '01234567890']


    def setUp(self):
        app.config['TESTING'] = True
        app.config['WTF_CSRF_ENABLED'] = False
        self.app = app.test_client()

    def test_endpoint_registration_correct_data(self):
        """
        This test checks that the correct data is processed correctly.
        :return:
        """
        for data in itertools.product(*self.CORRECT_DATA):
            with self.subTest(data=data):
                response = self.app.post('/registration', data=dict(zip(self.FIELDS, data)))
                response_data = response.data.decode('utf-8')
                self.assertEqual(response.status_code, 200)
                self.assertTrue(all([str(field) in response_data for field in data]))


    def test_endpoint_registration_missing_data(self):
        for field in [i for i in self.FIELDS if i != 'test']: # field test is optional
            current_data_set: Dict[str, Any] = dict.copy(self.CORRECT_DATA_COLLECTION)
            with self.subTest(data=current_data_set):
                for value in [None, '']:
                    current_data_set[field] = value
                    response = self.app.post('/registration', data=current_data_set)
                    response_data = response.data.decode('utf-8')
                    self.assertEqual(response.status_code, 400)
                    self.assertIn(f'{field.lower()} is required', response_data.lower())


    def test_endpoint_registration_incorrect_data(self):
        """
            Test for incorrect data at each field at the form.
            1. For each field with validator(skip DataRequired validator, like address)
            2. Prepare the Dict for request with correct value
            3. For each incorrect value for current Field
            4. Take the Dict and update the Field with incorrect value
            5. Send the request and check the response
            6. All responses must be 400 bad request.
            7. For specific fields test more specific errors:
                - Email: 'Invalid email format'
                - Phone & Phone2 & Phone3: 'Phone must be 10 digits'
                - Name: 'Name should be not less than 6 and in format: Aaaa A.A.'
                - Test: 'Field "test" must be between 10 and 10 integers long.'
        """
        for incorrect_field in [v for v in self.FIELDS if v != 'address']: # field address doesn't have validators
            current_list_name: str = f'INCORRECT_DATA_{incorrect_field.upper()}'
            current_incorrect_field_values_list: List[Any] = getattr(self, current_list_name)
            current_incorrect_data_set: Dict[str, Any] = dict.copy(self.CORRECT_DATA_COLLECTION) # prepare temp dict
            for item in current_incorrect_field_values_list:
                current_incorrect_data_set[incorrect_field] = item
                with self.subTest(data=current_incorrect_data_set):
                    response = self.app.post('/registration', data=current_incorrect_data_set)
                    response_data = response.data.decode('utf-8')
                    self.assertEqual(response.status_code, 400)
                    if incorrect_field == 'email':
                        self.assertIn('Invalid email format'.lower(), response_data.lower())
                    elif incorrect_field in ['phone', 'phone2', 'phone3']:
                        self.assertIn('Phone must be 10 digits'.lower(), response_data.lower())
                    elif incorrect_field == 'name':
                        self.assertIn('Name should be not less than 6 and in format: Aaaa A.A.'.lower(),
                                     response_data.lower())
                    elif incorrect_field == 'test':
                        self.assertIn('Field "test" must be between 10 and 10 integers long.'.lower(),
                                      response_data.lower())


if __name__ == '__main__':
    unittest.main()
