"""
Задача 5: Тест для проверки выполнения асинхронной функции в отдельном потоке
"""
import pytest
import asyncio
import allure
from src.async_functions import AsyncThreadExecutor


@allure.feature('Асинхронные потоки')
@allure.story('Выполнение асинхронных функций в executor')
@allure.title('Проверка запуска асинхронных функций в отдельном потоке')
@allure.description('Тест проверяет корректность выполнения асинхронных функций через executor')
@allure.severity(allure.severity_level.CRITICAL)
class TestAsyncThread:
    """Класс для тестирования выполнения асинхронных функций в отдельном потоке"""
    
    @pytest.mark.asyncio
    @allure.title('Тест выполнения вычислительной задачи в executor')
    async def test_run_async_function_in_executor(self, event_loop):
        """
        Тест проверяет запуск асинхронной функции в отдельном потоке через executor
        
        Args:
            event_loop: Фикстура цикла событий pytest-asyncio
        """
        with allure.step('Подготовка тестовых данных'):
            input_value = 10
            expected_result = input_value * 2
            executor = AsyncThreadExecutor()
            allure.attach(str(input_value), name="Входное значение", attachment_type=allure.attachment_type.TEXT)
        
        with allure.step('Запуск асинхронной функции в executor'):
            result = await executor.run_in_executor(executor.compute_heavy_task, input_value)
        
        with allure.step('Проверка результата'):
            assert result == expected_result, f"Ожидалось {expected_result}, получено {result}"
            allure.attach(
                f"Входное значение: {input_value}\nРезультат: {result}",
                name="Результат вычислений",
                attachment_type=allure.attachment_type.TEXT
            )
    
    @pytest.mark.asyncio
    @allure.title('Тест параллельного выполнения нескольких задач')
    async def test_multiple_async_tasks_in_parallel(self, event_loop):
        """
        Тест проверяет параллельное выполнение нескольких асинхронных задач
        
        Args:
            event_loop: Фикстура цикла событий pytest-asyncio
        """
        with allure.step('Подготовка списка задач'):
            executor = AsyncThreadExecutor()
            input_values = [5, 10, 15, 20]
            allure.attach(str(input_values), name="Входные значения", attachment_type=allure.attachment_type.TEXT)
        
        with allure.step('Параллельный запуск задач'):
            tasks = [executor.compute_heavy_task(value) for value in input_values]
            results = await asyncio.gather(*tasks)
        
        with allure.step('Проверка результатов'):
            expected_results = [value * 2 for value in input_values]
            assert results == expected_results, f"Ожидалось {expected_results}, получено {results}"
            allure.attach(
                f"Входные значения: {input_values}\nРезультаты: {results}",
                name="Результаты параллельных вычислений",
                attachment_type=allure.attachment_type.TEXT
            )
    
    @pytest.mark.asyncio
    @allure.title('Тест выполнения задачи с большим значением')
    async def test_heavy_computation_with_large_value(self, event_loop):
        """
        Тест проверяет выполнение вычислений с большим значением
        
        Args:
            event_loop: Фикстура цикла событий pytest-asyncio
        """
        with allure.step('Подготовка больших данных'):
            input_value = 1000000
            expected_result = input_value * 2
            executor = AsyncThreadExecutor()
            allure.attach(str(input_value), name="Большое входное значение", attachment_type=allure.attachment_type.TEXT)
        
        with allure.step('Выполнение тяжелой вычислительной задачи'):
            result = await executor.compute_heavy_task(input_value)
        
        with allure.step('Проверка результата'):
            assert result == expected_result, f"Ожидалось {expected_result}, получено {result}"
            assert isinstance(result, int), "Результат должен быть целым числом"
            allure.attach(str(result), name="Результат", attachment_type=allure.attachment_type.TEXT)
    
    @pytest.mark.asyncio
    @allure.title('Тест выполнения задач с разными типами данных')
    async def test_async_tasks_with_different_types(self, event_loop):
        """
        Тест проверяет выполнение асинхронных задач с разными типами данных
        
        Args:
            event_loop: Фикстура цикла событий pytest-asyncio
        """
        with allure.step('Подготовка задач с разными типами'):
            executor = AsyncThreadExecutor()
            test_values = [0, -5, 100, 999]
            allure.attach(str(test_values), name="Тестовые значения", attachment_type=allure.attachment_type.TEXT)
        
        with allure.step('Выполнение задач'):
            results = []
            for value in test_values:
                result = await executor.compute_heavy_task(value)
                results.append(result)
        
        with allure.step('Проверка результатов'):
            expected_results = [value * 2 for value in test_values]
            assert results == expected_results, f"Ожидалось {expected_results}, получено {results}"
            
            # Проверка отдельных значений
            assert results[0] == 0, "Результат для 0 должен быть 0"
            assert results[1] == -10, "Результат для -5 должен быть -10"
            assert results[2] == 200, "Результат для 100 должен быть 200"
            
            allure.attach(
                f"Входные: {test_values}\nРезультаты: {results}",
                name="Детальные результаты",
                attachment_type=allure.attachment_type.TEXT
            )
    
    @pytest.mark.asyncio
    @allure.title('Тест измерения времени выполнения асинхронной задачи')
    async def test_async_task_execution_time(self, event_loop):
        """
        Тест проверяет время выполнения асинхронной задачи
        
        Args:
            event_loop: Фикстура цикла событий pytest-asyncio
        """
        import time
        
        with allure.step('Подготовка задачи'):
            executor = AsyncThreadExecutor()
            input_value = 50
        
        with allure.step('Измерение времени выполнения'):
            start_time = time.time()
            result = await executor.compute_heavy_task(input_value)
            end_time = time.time()
            execution_time = end_time - start_time
        
        with allure.step('Проверка результата и времени выполнения'):
            assert result == input_value * 2, "Результат должен быть корректным"
            assert execution_time >= 0.2, "Время выполнения должно быть не менее 0.2 секунды"
            
            allure.attach(
                f"Время выполнения: {execution_time:.4f} секунд\nРезультат: {result}",
                name="Метрики выполнения",
                attachment_type=allure.attachment_type.TEXT
            )
