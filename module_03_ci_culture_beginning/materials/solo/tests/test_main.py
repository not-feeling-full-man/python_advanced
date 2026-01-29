import unittest

from main import app

class TestSoloMain(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        app.config['DEBUG'] = False
        self.app = app.test_client()
        self.base_url = '/'

    def test_can_get_empty(self):
        url = self.base_url
        response = self.app.get(url)
        response_text = response.data.decode()
        correct_answer_str = 'Empty string'
        self.assertTrue(response_text==correct_answer_str)

    def test_response_is_str(self):
        inp_text: str = 'sdfdsf'
        url = self.base_url + inp_text
        response = self.app.get(url)
        response_text = response.data.decode()
        correct_answer_str = f'Elem <b>{inp_text}</b>: String<br>'
        self.assertTrue(response_text == correct_answer_str)
