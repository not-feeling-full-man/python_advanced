from typing import List
import heapq
import json

from flask import Flask, request
from werkzeug.exceptions import InternalServerError

from logger_json import logger



app = Flask(__name__)

def bubble_sort(array: List[int]) -> List[int]:
   n = len(array)

   for i in range(n):
       for j in range(i + 1, n):
           if array[i] > array[j]:
               array[i], array[j] = array[j], array[i]

   return array

def tim_sort(array: List[int]) -> List[int]:
   array.sort()

   return array

def heap_sort(array: List[int]) -> List[int]:
   data = []

   for val in array:
       heapq.heappush(data, val)

   return [heapq.heappop(data) for _ in range(len(data))]


ALGORITHMS = {
   "bubble": bubble_sort,
   "tim": tim_sort,
   "heap": heap_sort,
}


@app.route('/<algorithm_name>/', methods=['POST'])
def sort_endpoint(algorithm_name: str):
    if algorithm_name not in ALGORITHMS:
        logger.error(f'Algorithm {algorithm_name} not found. ')
        z_str: str = f'Algorithm not found. Available algorithms: {list(ALGORITHMS.keys())}'
        return z_str, 400

    logger.debug(f'Algorithm: {algorithm_name}')

    data_from_request = request.get_data(as_text=True)
    logger.debug(f'Data from request: {data_from_request}')

    array = json.loads(data_from_request)
    logger.debug(f'Array from request: {array}')

    result = ALGORITHMS[algorithm_name](array)
    logger.debug(f'Result: {result}')
    logger.debug(f'Formated result: {json.dumps(result)}')

    return f'{json.dumps(result)}\n', 200

@app.errorhandler(InternalServerError)
def handle_internal_server_error(error):
    return f'Something went wrong!!!', 500


if __name__ == '__main__':
    """
    curl -X POST -d '[1,3,7,2,4,6]'   http://localhost:5000/bubble/
    
    """
    logger.info("Starting the server")
    app.config['WTF_CSRF_ENABLED'] = False
    app.run(debug=True)
