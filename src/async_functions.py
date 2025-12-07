"""
Модуль с асинхронными функциями для тестирования
"""
import asyncio
from typing import Any


class AsyncPromiseHandler:
    """Класс для работы с асинхронными промисами"""
    
    @staticmethod
    async def successful_promise(value: Any) -> Any:
        """
        Асинхронная функция, которая успешно возвращает значение
        
        Args:
            value: Значение для возврата
            
        Returns:
            Переданное значение после задержки
        """
        await asyncio.sleep(0.1)  # Имитация асинхронной работы
        return value
    
    @staticmethod
    async def failing_promise(exception_type: type = ValueError, message: str = "Test error") -> None:
        """
        Асинхронная функция, которая выбрасывает исключение
        
        Args:
            exception_type: Тип исключения для выброса
            message: Сообщение об ошибке
            
        Raises:
            exception_type: Указанное исключение
        """
        await asyncio.sleep(0.1)  # Имитация асинхронной работы
        raise exception_type(message)


class AsyncHTTPClient:
    """Класс для выполнения асинхронных HTTP-запросов"""
    
    @staticmethod
    async def fetch_data(url: str) -> dict:
        """
        Выполняет GET-запрос к указанному URL
        
        Args:
            url: URL для запроса
            
        Returns:
            Словарь с данными ответа
        """
        import httpx
        
        async with httpx.AsyncClient() as client:
            response = await client.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                raise Exception(f"HTTP Error: {response.status_code}")


class AsyncThreadExecutor:
    """Класс для выполнения асинхронных функций в отдельном потоке"""
    
    @staticmethod
    async def compute_heavy_task(value: int) -> int:
        """
        Имитация тяжелой вычислительной задачи
        
        Args:
            value: Входное значение
            
        Returns:
            Результат вычислений
        """
        await asyncio.sleep(0.2)
        return value * 2
    
    @staticmethod
    async def run_in_executor(func, *args) -> Any:
        """
        Запускает функцию в отдельном потоке через executor
        
        Args:
            func: Функция для выполнения
            *args: Аргументы функции
            
        Returns:
            Результат выполнения функции
        """
        loop = asyncio.get_event_loop()
        # Запуск асинхронной функции через run_in_executor
        result = await loop.run_in_executor(None, lambda: asyncio.run(func(*args)))
        return result
