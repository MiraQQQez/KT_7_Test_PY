"""
Задача 1: Тест для проверки успешного разрешения promise (future)
"""
import pytest
import allure
from src.async_functions import AsyncPromiseHandler


@allure.feature('Асинхронные промисы')
@allure.story('Успешное разрешение промиса')
@allure.title('Проверка успешного возврата значения из асинхронной функции')
@allure.description('Тест проверяет, что асинхронная функция корректно возвращает ожидаемое значение')
@allure.severity(allure.severity_level.CRITICAL)
class TestPromiseSuccess:
    """Класс для тестирования успешного разрешения промисов"""
    
    @pytest.mark.asyncio
    @allure.title('Тест возврата строкового значения')
    async def test_successful_promise_with_string(self, event_loop):
        """
        Тест проверяет успешное разрешение промиса со строковым значением
        
        Args:
            event_loop: Фикстура цикла событий pytest-asyncio
        """
        with allure.step('Подготовка тестовых данных'):
            expected_value = "Hello, Async World!"
            handler = AsyncPromiseHandler()
        
        with allure.step('Вызов асинхронной функции'):
            result = await handler.successful_promise(expected_value)
        
        with allure.step('Проверка результата'):
            assert result == expected_value, f"Ожидалось {expected_value}, получено {result}"
            allure.attach(str(result), name="Полученное значение", attachment_type=allure.attachment_type.TEXT)
    
    @pytest.mark.asyncio
    @allure.title('Тест возврата числового значения')
    async def test_successful_promise_with_number(self, event_loop):
        """
        Тест проверяет успешное разрешение промиса с числовым значением
        
        Args:
            event_loop: Фикстура цикла событий pytest-asyncio
        """
        with allure.step('Подготовка тестовых данных'):
            expected_value = 42
            handler = AsyncPromiseHandler()
        
        with allure.step('Вызов асинхронной функции'):
            result = await handler.successful_promise(expected_value)
        
        with allure.step('Проверка результата'):
            assert result == expected_value, f"Ожидалось {expected_value}, получено {result}"
            assert isinstance(result, int), "Результат должен быть целым числом"
            allure.attach(str(result), name="Полученное значение", attachment_type=allure.attachment_type.TEXT)
    
    @pytest.mark.asyncio
    @allure.title('Тест возврата словаря')
    async def test_successful_promise_with_dict(self, event_loop):
        """
        Тест проверяет успешное разрешение промиса со словарем
        
        Args:
            event_loop: Фикстура цикла событий pytest-asyncio
        """
        with allure.step('Подготовка тестовых данных'):
            expected_value = {"name": "Igor", "role": "Developer"}
            handler = AsyncPromiseHandler()
        
        with allure.step('Вызов асинхронной функции'):
            result = await handler.successful_promise(expected_value)
        
        with allure.step('Проверка результата'):
            assert result == expected_value, f"Ожидалось {expected_value}, получено {result}"
            assert isinstance(result, dict), "Результат должен быть словарем"
            allure.attach(str(result), name="Полученный словарь", attachment_type=allure.attachment_type.JSON)
    
    @pytest.mark.asyncio
    @allure.title('Тест возврата списка')
    async def test_successful_promise_with_list(self, event_loop):
        """
        Тест проверяет успешное разрешение промиса со списком
        
        Args:
            event_loop: Фикстура цикла событий pytest-asyncio
        """
        with allure.step('Подготовка тестовых данных'):
            expected_value = [1, 2, 3, 4, 5]
            handler = AsyncPromiseHandler()
        
        with allure.step('Вызов асинхронной функции'):
            result = await handler.successful_promise(expected_value)
        
        with allure.step('Проверка результата'):
            assert result == expected_value, f"Ожидалось {expected_value}, получено {result}"
            assert isinstance(result, list), "Результат должен быть списком"
            assert len(result) == 5, "Длина списка должна быть 5"
            allure.attach(str(result), name="Полученный список", attachment_type=allure.attachment_type.TEXT)
