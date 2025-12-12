# DiplomProjekt_Kinopoisk
# Проект автотестов для Кинопоиска

## Описание проекта

Автоматизированные тесты для веб-сайта Кинопоиск и его API. Проект включает UI и API тесты для проверки функциональности платформы.

## Предварительные требования

- Установить Python 3.8+
- Установить Chrome браузер (последняя версия)
- Получить API ключ Кинопоиска (на api.kinopoisk.dev)

## Установка

1. Установить зависимости:

pip install -r requirements.txt

2 
API_URL=https://api.kinopoisk.dev/v1.4
key=ваш_ключ_здесь
BASE_URL=https://www.kinopoisk.ru
BROWSER=chrome

 Режимы запуска тестов
1 Запустить только UI тесты
pytest -v test_ui.py

2 Запустить только API тесты
pytest -v test_api.py

3 Запустить все тесты
pytest -v

Запустить тесты с генерацией Allure отчета

pytest --alluredir=allure-results
allure generate allure-results -o allure-report --clean
allure open allure-report

Структура проекта

Diplom/
├── Tests/
├── pytest.ini
├── requirements.txt
└── README.md


Конфигурация
Проверить настройки

python -c "from config import settings; settings.print_config_summary()"

Устранение проблем
-API_KEY не установлен
-Проверить корректность API ключа
-Ошибки WebDriver
-Убедиться что Chrome установлен
-Ошибки импорта
-Проверить установку зависимостей
-Запустить pip install -r requirements.txt

Ссылки
Финальный проект по ручному тестированию: 

API документация Кинопоиска: https://api.kinopoisk.dev

Официальный сайт Кинопоиска: https://www.kinopoisk.ru

Проект выполнен: Гулевич Марина