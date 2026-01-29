import unittest
from .block_errors import BlockErrors

class TestBlockErrors(unittest.TestCase):

    def test_block_ignore_errors(self):
        try:
            with BlockErrors({ZeroDivisionError}):
                a = 1 / 0
        except:
            self.fail()

    def test_block_raise_errors(self):
        with self.assertRaises(TypeError):
            try:
                with BlockErrors((ZeroDivisionError)):
                    a = 1 / '0'
            except TypeError:
                raise TypeError
            except Exception:
                pass

    def test_block_ignore_inner_errors(self):
        try:
            with BlockErrors((ZeroDivisionError)):
                try:
                    with BlockErrors((ZeroDivisionError)):
                        a = 1 / 0
                except:
                    pass
        except:
            self.fail()

    def test_block_nested_errors_ignore(self):
        try:
            with BlockErrors({ArithmeticError}):
                a = 1 / 0
        except:
            self.fail()


if __name__ == '__main__':
    unittest.main()
