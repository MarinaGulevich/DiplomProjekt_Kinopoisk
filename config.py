# UI тесты
MAIN_URL = 'https://www.kinopoisk.ru'
TITLE = ('Кинопоиск.Онлайн-кинотеатр. '
         'Фильмы сериалы мультфильмы.')

# API тесты
BASE_URL = "https://api.kinopoisk.dev/v1.4"
API_KEY = "your_api_key_here"

# Тестовые данные
VALID_SEARCHES = [
    "Любовь и голуби",
    "Девин Лин Шэйвер",
    "1984"
]
VALID_MOVIE_ID = 45146
EMPTY_QUERY = ""
INVALID_QUERY = "5+7"
SPECIAL_CHARS_QUERY = "*&\"^^№%_)$#@!*_)*?:%--__#%:"
RUSSIAN_NO_SPACES = "ТимКаллингвортХадсон"
INVALID_MOVIE_ID = 452575