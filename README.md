# Проект тестирования асинхронных функций с pytest и Allure

## Описание проекта

Проект содержит 5 задач по асинхронному тестированию с использованием pytest, pytest-asyncio и Allure для генерации отчетов.

## Структура проекта

```
KT_7_Test_PY/
├── src/                          # Исходный код приложения
│   ├── __init__.py
│   ├── async_functions.py        # Асинхронные функции для тестирования
│   └── database/
│       ├── __init__.py
│       └── db_manager.py         # Менеджер работы с БД
├── tests/                        # Тесты
│   ├── __init__.py
│   ├── test_promise_success.py   # Задача 1: Тест успешного promise
│   ├── test_promise_exception.py # Задача 2: Тест promise с исключением
│   ├── test_http_request.py      # Задача 3: Тест HTTP-запросов
│   ├── test_database.py          # Задача 4: Тест работы с БД
│   └── test_async_thread.py      # Задача 5: Тест асинхронных потоков
├── pytest.ini                    # Конфигурация pytest
├── requirements.txt              # Зависимости проекта
└── README.md                     # Документация
```

## Задачи

### Задача 1: Тест успешного разрешения promise
- Файл: `tests/test_promise_success.py`
- Проверяет успешное возвращение значений из асинхронных функций
- Тестирует различные типы данных: строки, числа, словари, списки

### Задача 2: Тест отклонения promise с исключением
- Файл: `tests/test_promise_exception.py`
- Проверяет корректный выброс исключений из асинхронных функций
- Тестирует различные типы исключений: ValueError, TypeError, RuntimeError, пользовательские

### Задача 3: Тест HTTP-запросов
- Файл: `tests/test_http_request.py`
- Проверяет выполнение асинхронных HTTP-запросов через aiohttp
- Использует JSONPlaceholder API для тестирования

### Задача 4: Тест работы с базой данных
- Файл: `tests/test_database.py`
- Проверяет асинхронную работу с SQLite через aiosqlite
- Тестирует операции: создание, чтение, удаление записей

### Задача 5: Тест асинхронных функций в отдельном потоке
- Файл: `tests/test_async_thread.py`
- Проверяет выполнение асинхронных функций через executor
- Тестирует параллельное выполнение задач

## Установка зависимостей

```bash
pip install -r requirements.txt
```

## Установка Allure (для генерации отчетов)

### Windows (через Scoop)
```bash
scoop install allure
```

### Windows (через Chocolatey)
```bash
choco install allure
```

### MacOS (через Homebrew)
```bash
brew install allure
```

### Linux
```bash
# Скачать и распаковать из https://github.com/allure-framework/allure2/releases
```

## Запуск тестов

### Запуск всех тестов
```bash
pytest
```

### Запуск конкретного теста
```bash
pytest tests/test_promise_success.py
```

### Запуск с подробным выводом
```bash
pytest -v -s
```

### Запуск с генерацией Allure отчета
```bash
pytest --alluredir=allure-results
```

## Генерация и просмотр Allure отчета

### Генерация отчета
```bash
pytest --alluredir=allure-results
```

### Просмотр отчета
```bash
allure serve allure-results
```

### Генерация статического отчета
```bash
allure generate allure-results -o allure-report --clean
```

## Особенности реализации

### ООП структура
- Все функции организованы в классы
- Использование принципов инкапсуляции и разделения ответственности

### Allure декораторы
- `@allure.feature()` - группировка по функциональности
- `@allure.story()` - группировка по пользовательским историям
- `@allure.title()` - название теста
- `@allure.description()` - описание теста
- `@allure.severity()` - уровень важности
- `@allure.step()` - шаги выполнения теста
- `allure.attach()` - прикрепление данных к отчету

### Асинхронность
- Использование `async/await` синтаксиса
- Декоратор `@pytest.mark.asyncio` для асинхронных тестов
- Фикстура `event_loop` для управления циклом событий

## Автор

Игорь - Разработчик

## Технологии

- Python 3.8+
- pytest 7.4.3
- pytest-asyncio 0.21.1
- aiohttp 3.9.1
- aiosqlite 0.19.0
- allure-pytest 2.13.2
