from .utils import search, unescape
from .exceptions import *
from .category import Category
from .question import Question
import json
import requests
import requests_cache

requests_cache.install_cache(backend='memory', expire_after=3600)


class Client:
    """
        Represents an OpenTDB session client.

        Parameters
        ----------
        - `Optional[str]` token: The default token the client uses.
    """

    def __init__(self, token=None):
        self.__API_BASE = 'https://opentdb.com'
        self.__API_ENDPOINT = '/api.php'
        self.__API_TOKEN_ENDPOINT = '/api_token.php'
        self.__API_CATEGORY_ENDPOINT = '/api_category.php'
        self.__API_COUNT_ENDPOINT = '/api_count_global.php'
        self.__API_HEADERS = {
            'User-Agent': 'OpenTDBpy / 1.0.0'
        }
        self.__TOKEN = token

    def __get_request(self, url, params=None, use_cache=False):
        """
            Function used by the client to internally fetch data.

            Parameters
            ----------
            - `str` url: The url to fetch data.
            - `Optional[dict]` params: The query parameters used in the url.
            - `Optional[bool]` use_cache: Used to determine whether to pull data from cache.
        """
        def request():
            return requests.get(url=url, params=params, headers=self.__API_HEADERS)

        try:
            if use_cache:
                res = request()
            else:
                with requests_cache.disabled():
                    res = request()
        except requests.exceptions.RequestException:
            raise ConnectionError('Failed to connect to OpenTDB.')
        try:
            res.raise_for_status()
            res = res.json()
            if res.get('response_code'):
                res_code = res['response_code']
                if res_code == 1:
                    raise ResponseError('OpenTDB returned no results.')
                if res_code == 2:
                    raise ResponseError(
                        'OpenTDB was passed an invalid parameter.')
                if res_code == 3:
                    raise ResponseError(
                        'OpenTDB could not find your session token.')
                if res_code == 4:
                    raise ResponseError(
                        'OpenTDB has reached the max number of questions for your token. Reset it or get a new one.')
            return res
        except requests.exceptions.HTTPError:
            raise HTTPError(
                'The request to OpenTDB has failed and return an error.')
        except ValueError:
            raise APIError('OpenTDB response was not valid.')
        except ResponseError as e:
            raise e
        except:
            raise OpenTDBException(
                'An unknown error was raised when trying to parse the response.')

    def get_token(self):
        """
            This calls the API and sets the internal token.

            Parameters
            ----------
            - None
        """
        url = self.__API_BASE + self.__API_TOKEN_ENDPOINT
        params = {'command': 'request'}
        res = self.__get_request(url=url, params=params)
        self.__TOKEN = res['token']

    def set_token(self, token):
        """
            Sets the internal token.

            Parameters
            ----------
            - `str` token: The session token string.
        """
        self.__TOKEN = token

    def reset_token(self):
        """
            Calls the API to reset the token and the questions.

            Parameters
            ----------
            - None
        """
        url = self.__API_BASE + self.__API_TOKEN_ENDPOINT
        params = {
            'command': 'reset',
            'token': self.__TOKEN
        }
        res = self.__get_request(url=url, params=params)
        self.__TOKEN = res['token']

    def get_categories(self):
        """
            Grabs the list of categories from the API or cache.

            Parameters
            ----------
            - None
        """
        url = self.__API_BASE + self.__API_CATEGORY_ENDPOINT
        res = self.__get_request(url=url, use_cache=True)
        category_list = []
        category_list.insert(0, Category({'id': 0, 'name': 'Any Category'}))
        for category in res['trivia_categories']:
            category_list.append(Category(unescape(category)))
        return category_list

    def get_category(self, **kwargs):
        """
            Grabs a specific category from the API or cache.

            Parameters
            ----------
            - `kwargs` params: The parameters to filter categories.
        """
        categories = self.get_categories()
        category = search(categories, **kwargs)
        if category == None:
            raise CategoryError(
                'Could not find a category with the input arguments.')
        return category

    def get_questions(self, amount: int = 10, category: (str, int) = 0, type: str = 'multiple', use_token=False):
        """
            Grabs questions from the API.
            By default, it does not use your session token.

            Parameters
            ----------
            - `Optional[int]` amount: The number of questions to return.
            - `Optional[str/int]` category: The category each question uses.
            - `Optional[str]` type: The question type.
            - `Optional[bool]` use_token: Determines whether to use the session token or not.
        """
        url = self.__API_BASE + self.__API_ENDPOINT
        if isinstance(category, str):
            category = self.get_category(name=category)
            category = category.id
        params = {
            'amount': amount,
            'category': category,
            'type': type,
            use_token and 'token': self.__TOKEN or None
        }
        res = self.__get_request(url=url, params=params)
        questions_res = res['results']
        questions_lst = []
        for question in questions_res:
            question['category'] = self.get_category(id=category)
            questions_lst.append(Question(unescape(question)))
        return questions_lst
