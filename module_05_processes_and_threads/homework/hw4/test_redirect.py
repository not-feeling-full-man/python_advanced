import unittest
from redirect import Redirect

class TestRedirect(unittest.TestCase):
    def test_stdout_redirected(self):
        with Redirect(stdout=open('test_stdout_unittest.txt', 'w')):
            print(f'Test stdout redirected')

        with open('test_stdout_unittest.txt', 'r') as test_file_stream:
            self.assertEqual(test_file_stream.read(),'Test stdout redirected\n')

    def test_stderr_redirected(self):
        try:
            with Redirect(stderr=open('test_stderr_unittest.txt', 'w')):
               raise Exception(f'Test stderr redirected')
        except:
            self.assertTrue(False, 'Test stderr redirected')
        else:
            with open('test_stderr_unittest.txt', 'r') as test_file_stream:
                self.assertIn('Test stderr redirected', test_file_stream.read())




if __name__ == '__main__':
    #unittest.main()
    with open('test_results.txt', 'a') as test_file_stream:
        runner = unittest.TextTestRunner(stream=test_file_stream)
        unittest.main(testRunner=runner)
