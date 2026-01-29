В Вебинаре есть такой код при тестировании Accounting:

class Accounting(unittest.TestCase):
    TEST_STORAGE = generate_test_storage()
    # Тут понятно, заполняем атрибут класса TEST_STORAGE значениями

    @classmethod
    def setUpClass(cls) -> None:
        app.config['TESTING'] = True
        app.config['DEBUG'] = False
        cls.app = app.test_client()
        тоже все понятно - делаем предустановку на уровне класса
        
        а вот, что значит следующая строка:
        storage.update(AccouningTest.TEST_STORAGE)
    
    