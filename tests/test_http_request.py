"""
Задача 3: Тест для проверки HTTP-запросов к внешнему API
"""
import pytest
import allure
from src.async_functions import AsyncHTTPClient


@allure.feature('HTTP запросы')
@allure.story('Асинхронные GET запросы к API')
@allure.title('Проверка выполнения HTTP-запросов через httpx')
@allure.description('Тест проверяет корректность выполнения асинхронных HTTP-запросов к внешнему API')
@allure.severity(allure.severity_level.CRITICAL)
class TestHTTPRequest:
    """Класс для тестирования асинхронных HTTP-запросов"""
    
    @pytest.mark.asyncio
    @allure.title('GET запрос к JSONPlaceholder API - получение пользователя')
    async def test_fetch_user_data(self, event_loop):
        """
        Тест проверяет получение данных пользователя через API
        
        Args:
            event_loop: Фикстура цикла событий pytest-asyncio
        """
        with allure.step('Подготовка URL для запроса'):
            url = "https://jsonplaceholder.typicode.com/users/1"
            client = AsyncHTTPClient()
            allure.attach(url, name="URL запроса", attachment_type=allure.attachment_type.TEXT)
        
        with allure.step('Выполнение GET запроса'):
            result = await client.fetch_data(url)
        
        with allure.step('Проверка структуры ответа'):
            assert isinstance(result, dict), "Ответ должен быть словарем"
            assert "id" in result, "В ответе должно быть поле 'id'"
            assert "name" in result, "В ответе должно быть поле 'name'"
            assert "email" in result, "В ответе должно быть поле 'email'"
            assert result["id"] == 1, "ID пользователя должен быть 1"
            
            allure.attach(
                str(result),
                name="Полученные данные пользователя",
                attachment_type=allure.attachment_type.JSON
            )
    
    @pytest.mark.asyncio
    @allure.title('GET запрос к JSONPlaceholder API - получение поста')
    async def test_fetch_post_data(self, event_loop):
        """
        Тест проверяет получение данных поста через API
        
        Args:
            event_loop: Фикстура цикла событий pytest-asyncio
        """
        with allure.step('Подготовка URL для запроса'):
            url = "https://jsonplaceholder.typicode.com/posts/1"
            client = AsyncHTTPClient()
            allure.attach(url, name="URL запроса", attachment_type=allure.attachment_type.TEXT)
        
        with allure.step('Выполнение GET запроса'):
            result = await client.fetch_data(url)
        
        with allure.step('Проверка структуры ответа'):
            assert isinstance(result, dict), "Ответ должен быть словарем"
            assert "userId" in result, "В ответе должно быть поле 'userId'"
            assert "id" in result, "В ответе должно быть поле 'id'"
            assert "title" in result, "В ответе должно быть поле 'title'"
            assert "body" in result, "В ответе должно быть поле 'body'"
            assert result["id"] == 1, "ID поста должен быть 1"
            
            allure.attach(
                f"Title: {result['title']}\nBody: {result['body']}",
                name="Содержимое поста",
                attachment_type=allure.attachment_type.TEXT
            )
    
    @pytest.mark.asyncio
    @allure.title('GET запрос к JSONPlaceholder API - получение списка todos')
    async def test_fetch_todos_list(self, event_loop):
        """
        Тест проверяет получение списка задач через API
        
        Args:
            event_loop: Фикстура цикла событий pytest-asyncio
        """
        with allure.step('Подготовка URL для запроса'):
            url = "https://jsonplaceholder.typicode.com/todos/1"
            client = AsyncHTTPClient()
            allure.attach(url, name="URL запроса", attachment_type=allure.attachment_type.TEXT)
        
        with allure.step('Выполнение GET запроса'):
            result = await client.fetch_data(url)
        
        with allure.step('Проверка структуры ответа'):
            assert isinstance(result, dict), "Ответ должен быть словарем"
            assert "userId" in result, "В ответе должно быть поле 'userId'"
            assert "id" in result, "В ответе должно быть поле 'id'"
            assert "title" in result, "В ответе должно быть поле 'title'"
            assert "completed" in result, "В ответе должно быть поле 'completed'"
            assert isinstance(result["completed"], bool), "Поле 'completed' должно быть булевым"
            
            allure.attach(
                f"Todo ID: {result['id']}\nTitle: {result['title']}\nCompleted: {result['completed']}",
                name="Информация о задаче",
                attachment_type=allure.attachment_type.TEXT
            )
    
    @pytest.mark.asyncio
    @allure.title('GET запрос к JSONPlaceholder API - получение комментария')
    async def test_fetch_comment_data(self, event_loop):
        """
        Тест проверяет получение данных комментария через API
        
        Args:
            event_loop: Фикстура цикла событий pytest-asyncio
        """
        with allure.step('Подготовка URL для запроса'):
            url = "https://jsonplaceholder.typicode.com/comments/1"
            client = AsyncHTTPClient()
            allure.attach(url, name="URL запроса", attachment_type=allure.attachment_type.TEXT)
        
        with allure.step('Выполнение GET запроса'):
            result = await client.fetch_data(url)
        
        with allure.step('Проверка структуры ответа'):
            assert isinstance(result, dict), "Ответ должен быть словарем"
            assert "postId" in result, "В ответе должно быть поле 'postId'"
            assert "id" in result, "В ответе должно быть поле 'id'"
            assert "name" in result, "В ответе должно быть поле 'name'"
            assert "email" in result, "В ответе должно быть поле 'email'"
            assert "body" in result, "В ответе должно быть поле 'body'"
            assert "@" in result["email"], "Email должен содержать символ '@'"
            
            allure.attach(
                str(result),
                name="Данные комментария",
                attachment_type=allure.attachment_type.JSON
            )
