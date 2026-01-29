from os import PathLike

import contextlib



class SavedFile:
    def __init__(self, filename: str | PathLike, process_mode: str = 'r'):
        self.filename: str | PathLike = filename
        self.process_mode: str = process_mode

    def __enter__(self):
        self.file_itself = open(self.filename, self.process_mode)
        return self.file_itself

    def __exit__(self, exc_type, exc_value, exc_traceback):
        print(f'Exception {exc_type} {exc_value} {exc_traceback}.')
        self.file_itself.close()
        return True


@contextlib.contextmanager
def savefile(filename: str | PathLike, process_mode: str = 'r'):
    try:
        file_itself = open(filename, process_mode)
        yield file_itself
    except Exception as e:
        print(f'Exception {e}.')
    finally:
        if file_itself:
            file_itself.close()



if __name__ == '__main__':

    # with SavedFile('ex1.txt', 'w') as f:
    #     f.write('123\n')
    #     f.write('456\n')
    #     #f.just('789')
    #     f.write('901\n')

    with savefile('ex2.txt', 'w') as f:
        f.write('123\n')
        f.write('456\n')
        f.just('789')
        f.write('901\n')