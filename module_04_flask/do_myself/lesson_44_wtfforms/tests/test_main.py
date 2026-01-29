from unittest import TestCase
from typing import Dict, List
from main import app


class TestMainApp(TestCase):
    """Test the main app.
    - check correct response for valid data
    - check form validation
    - return error for empty fields
    - check phone format
    - check name format
    """
    TEST_DATA = {"email": "test@test.com",
                'phone': '1234567890',
                'name': 'Name A.A.',
                'address': 'test address',
                'index': '123456',
                'comment': 'test comment'}

    @classmethod
    def setUp(cls):
        """Set up the test app."""
        app.config['DEBUG'] = False
        app.config['TESTING'] = True
        app.config['WTF_CSRF_ENABLED'] = False
        cls.app = app.test_client()


    def test_form_endpoint_correct_response(self) -> None:
        """Test that the form endpoint returns a success response code."""

        res = self.app.post('/form', data=self.TEST_DATA)
        print(res.data.decode('utf-8'))
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.data.decode('utf-8'), 'Form email: test@test.com, phone: +71234567890')

    def test_form_endpoint_post_validation(self) -> None:
        """Test that the form endpoint returns validation errors for int fields."""
        wrong_data = self.TEST_DATA.copy()
        wrong_data['phone'] = '012345678a'
        wrong_data['index'] = '12345a'
        response = self.app.post('/form', data=wrong_data)
        self.assertEqual(response.status_code, 400)
        self.assertIn(
            "Invalid data: {'phone': ['Not a valid integer value.'], 'index': ['Not a valid integer value.']}",
        response.data.decode('utf-8'))

    def test_form_endpoint_post_error_for_empty_fields(self) -> None:
        """Test that the form endpoint returns an errors for empty fields."""
        wrong_data: Dict[str, str] = self.TEST_DATA.copy()
        wrong_fields_list: List[str] = ['email', 'name', 'address', 'comment']
        for field in wrong_fields_list:
            wrong_data[field] = ''

        response = self.app.post('/form', data=wrong_data)
        response_data = response.data.decode('utf-8')
        self.assertEqual(response.status_code, 400)
        self.assertTrue(all(field in response_data for field in wrong_fields_list))

    def test_form_endpoint_post_error_for_phone_format(self) -> None:
        """Test that the form endpoint returns an error for invalid phone format == 10 digits."""
        wrong_data = self.TEST_DATA.copy()
        wrong_data['phone'] = '012345678'
        response = self.app.post('/form', data=wrong_data)
        self.assertEqual(response.status_code, 400)
        self.assertIn('Error: parameter phone should be 10 digits.', response.data.decode('utf-8'))

    def test_form_endpoint_post_error_for_name_format(self) -> None:
        """Test that the form endpoint returns an error for invalid name format."""
        wrong_data = self.TEST_DATA.copy()
        wrong_data['name'] = '123456789'
        response = self.app.post('/form', data=wrong_data)
        self.assertEqual(response.status_code, 400)
        self.assertIn('Error: parameter name incorrect name.', response.data.decode('utf-8'))
