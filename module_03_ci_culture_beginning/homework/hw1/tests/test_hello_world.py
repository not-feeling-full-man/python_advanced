import unittest

from freezegun import freeze_time

from ..hello_word_with_day import app

GREETINGS = (
    'понедельника!',
    'вторника!',
    'среды!',
    'четверга!',
    'пятницы!',
    'субботы!',
    'воскресенья!'
)

class TestHelloWorldWithDay(unittest.TestCase):
    def setUp(self) -> None:
        app.config['TESTING'] = True
        app.config['DEBUG'] = False
        self.app = app.test_client()
        self.url = '/hello-world/'

    def test_user_name_in_response(self) -> None:
        zuser: str = 'username'
        response = self.app.get(self.url + zuser)
        print(response)
        response_text: str = response.data.decode()
        response_name: str = response_text[response_text.index(',') + 1:response_text.index('.')].strip()
        print(response_text)
        print(response_name)
        self.assertEqual(zuser, response_name)

    def test_correct_weekday_in_response(self) -> None:
        """
        We have to check that program correctly return weekday name for different dates
        Test == comparing standard with data
        In my case, standard = 2001-01-01 == Monday
        """
        zuser: str = 'username'
        for i in range(0, 7):
            str_date: str = '2001-01-0' + str(i + 1)
            with self.subTest(i), freeze_time(str_date):
                response = self.app.get(self.url + zuser)
                response_text: str = response.data.decode()
                response_weekday: str = response_text.split(' ')[-1]
                self.assertEqual(GREETINGS[i], response_weekday)
