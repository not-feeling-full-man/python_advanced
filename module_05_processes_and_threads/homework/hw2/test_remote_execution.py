import unittest
from flask import Flask, Response
from remote_execution import app, CodeForm


class TestRemoteExecution(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        app.config['TESTING'] = True
        app.config['DEBUG'] = False
        app.config['WTF_CSRF_ENABLED'] = False
        app.app_context().push()
        cls.app: Flask = app.test_client()
        cls.url: str = '/'

    @classmethod
    def tearDownClass(cls):
        app.app_context().pop()

    def test_endpoint_works_with_post_request(self) -> None:
        """
            Test the endpoint works with POST request.
        :return:
        """
        code_string: str = 'print("Hello, World!")'
        code_timeout: int = 1
        response = self.app.post(self.url,
                                 data= dict(code=code_string, timeout=code_timeout)
                                 )
        self.assertEqual(200, response.status_code)

    def test_field_code_validation_negative(self) -> None:
        """
            Flask form field "code" validation
            Only one validation for code field - not empty
        """
        response = self.app.post(self.url
                                 ,data={'code': '', 'timeout': 2}
                                 ,follow_redirects=True
                                 )
        response_data = response.data.decode('utf-8')

        self.assertIn('Code is required', response_data)

    def test_form_validation_negative_one(self) -> None:
        """
            Flask form field "timeout" validation
            Value should be in range 1-30
            Wrong range
        """
        timeout_values_for_test = [-1, 31, 100]
        with self.subTest(timeout_values=timeout_values_for_test):
            for value in timeout_values_for_test:
                current_data: dict = dict(code='print("Hello, World!")', timeout=value)
                response = self.app.post(self.url, data=current_data)
                response_data = response.data.decode('utf-8')
                self.assertEqual(response.status_code, 400)
                self.assertIn('Number must be between 1 and 30.', response_data)

    def test_form_validation_negative_two(self) -> None:
        """
            Flask form field "timeout" validation
            Value should be in range 1-30
            Wrong data type
        """
        timeout_values_for_test = [0, 1.1, 'ggg']
        with self.subTest(timeout_values=timeout_values_for_test):
            for value in timeout_values_for_test:
                current_data: dict = dict(code='print("Hello, World!")', timeout=value)
                response = self.app.post(self.url, data=current_data)
                response_data = response.data.decode('utf-8')
                self.assertEqual(response.status_code, 400)
                self.assertIn('Wrong timeout value', response_data)

    def test_execution_timeout(self) -> None:
        code: str = 'import time; time.sleep(10)'
        timeout: int = 2
        response = self.app.post(self.url, data=dict(code=code, timeout=timeout))
        response_data = response.data.decode('utf-8')
        self.assertEqual(response.status_code, 200)
        self.assertIn('sec expired. Process killed', response_data)

    def test_processes_limitations(self) -> None:
        code: str = (f"from subprocess import run\n"
                     "run(['./mega_kill.sh'])")

        timeout: int = 5
        response = self.app.post(self.url, data=dict(code=code, timeout=timeout))
        response_data = response.data.decode('utf-8')
        self.assertEqual(response.status_code, 200)
        self.assertIn('[Errno 11] Resource temporarily unavailable', response_data)

if __name__ == '__main__':
    unittest.main()
