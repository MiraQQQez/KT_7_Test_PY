"""
Задача 2: Тест для проверки отклонения promise с исключением
"""
import pytest
import allure
from src.async_functions import AsyncPromiseHandler


@allure.feature('Асинхронные промисы')
@allure.story('Отклонение промиса с исключением')
@allure.title('Проверка выброса исключений из асинхронной функции')
@allure.description('Тест проверяет, что асинхронная функция корректно выбрасывает ожидаемые исключения')
@allure.severity(allure.severity_level.CRITICAL)
class TestPromiseException:
    """Класс для тестирования отклонения промисов с исключениями"""
    
    @pytest.mark.asyncio
    @allure.title('Тест выброса ValueError')
    async def test_failing_promise_with_value_error(self, event_loop):
        """
        Тест проверяет, что функция выбрасывает ValueError с ожидаемым сообщением
        
        Args:
            event_loop: Фикстура цикла событий pytest-asyncio
        """
        with allure.step('Подготовка тестовых данных'):
            expected_message = "Invalid value provided"
            handler = AsyncPromiseHandler()
        
        with allure.step('Вызов асинхронной функции и проверка исключения'):
            with pytest.raises(ValueError) as exc_info:
                await handler.failing_promise(ValueError, expected_message)
        
        with allure.step('Проверка сообщения об ошибке'):
            assert str(exc_info.value) == expected_message, \
                f"Ожидалось сообщение '{expected_message}', получено '{str(exc_info.value)}'"
            allure.attach(
                str(exc_info.value),
                name="Сообщение об ошибке",
                attachment_type=allure.attachment_type.TEXT
            )
    
    @pytest.mark.asyncio
    @allure.title('Тест выброса TypeError')
    async def test_failing_promise_with_type_error(self, event_loop):
        """
        Тест проверяет, что функция выбрасывает TypeError
        
        Args:
            event_loop: Фикстура цикла событий pytest-asyncio
        """
        with allure.step('Подготовка тестовых данных'):
            expected_message = "Wrong type provided"
            handler = AsyncPromiseHandler()
        
        with allure.step('Вызов асинхронной функции и проверка исключения'):
            with pytest.raises(TypeError) as exc_info:
                await handler.failing_promise(TypeError, expected_message)
        
        with allure.step('Проверка сообщения об ошибке'):
            assert str(exc_info.value) == expected_message
            allure.attach(
                f"Тип исключения: {type(exc_info.value).__name__}\nСообщение: {str(exc_info.value)}",
                name="Информация об исключении",
                attachment_type=allure.attachment_type.TEXT
            )
    
    @pytest.mark.asyncio
    @allure.title('Тест выброса RuntimeError')
    async def test_failing_promise_with_runtime_error(self, event_loop):
        """
        Тест проверяет, что функция выбрасывает RuntimeError
        
        Args:
            event_loop: Фикстура цикла событий pytest-asyncio
        """
        with allure.step('Подготовка тестовых данных'):
            expected_message = "Runtime error occurred"
            handler = AsyncPromiseHandler()
        
        with allure.step('Вызов асинхронной функции и проверка исключения'):
            with pytest.raises(RuntimeError) as exc_info:
                await handler.failing_promise(RuntimeError, expected_message)
        
        with allure.step('Проверка сообщения об ошибке'):
            assert str(exc_info.value) == expected_message
            assert isinstance(exc_info.value, RuntimeError)
            allure.attach(
                str(exc_info.value),
                name="RuntimeError сообщение",
                attachment_type=allure.attachment_type.TEXT
            )
    
    @pytest.mark.asyncio
    @allure.title('Тест выброса пользовательского исключения')
    async def test_failing_promise_with_custom_exception(self, event_loop):
        """
        Тест проверяет, что функция выбрасывает пользовательское исключение
        
        Args:
            event_loop: Фикстура цикла событий pytest-asyncio
        """
        with allure.step('Создание пользовательского исключения'):
            class CustomError(Exception):
                """Пользовательское исключение для тестирования"""
                pass
            
            expected_message = "Custom error message"
            handler = AsyncPromiseHandler()
        
        with allure.step('Вызов асинхронной функции и проверка исключения'):
            with pytest.raises(CustomError) as exc_info:
                await handler.failing_promise(CustomError, expected_message)
        
        with allure.step('Проверка сообщения об ошибке'):
            assert str(exc_info.value) == expected_message
            allure.attach(
                f"Пользовательское исключение: {type(exc_info.value).__name__}",
                name="Тип исключения",
                attachment_type=allure.attachment_type.TEXT
            )
