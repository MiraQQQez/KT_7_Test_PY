"""
Задача 4: Тест для проверки работы с базой данных SQLite
"""
import pytest
import allure
from src.database.db_manager import AsyncDatabaseManager


@allure.feature('База данных')
@allure.story('Операции с SQLite через aiosqlite')
@allure.title('Проверка асинхронной работы с базой данных')
@allure.description('Тест проверяет корректность выполнения операций с БД: создание, чтение, обновление, удаление')
@allure.severity(allure.severity_level.CRITICAL)
class TestDatabase:
    """Класс для тестирования асинхронной работы с базой данных"""
    
    @pytest.fixture
    async def db_manager(self, event_loop):
        """
        Фикстура для создания и настройки менеджера БД
        
        Args:
            event_loop: Фикстура цикла событий pytest-asyncio
            
        Yields:
            AsyncDatabaseManager: Настроенный менеджер БД
        """
        with allure.step('Инициализация менеджера БД'):
            manager = AsyncDatabaseManager(":memory:")
            await manager.connect()
            await manager.create_table()
            allure.attach("База данных в памяти создана", name="Статус БД", attachment_type=allure.attachment_type.TEXT)
        
        yield manager
        
        with allure.step('Закрытие соединения с БД'):
            await manager.disconnect()
    
    @pytest.mark.asyncio
    @allure.title('Тест добавления пользователя в БД')
    async def test_add_user_to_database(self, db_manager, event_loop):
        """
        Тест проверяет корректное добавление нового пользователя в БД
        
        Args:
            db_manager: Фикстура менеджера БД
            event_loop: Фикстура цикла событий pytest-asyncio
        """
        with allure.step('Подготовка данных пользователя'):
            name = "Игорь"
            email = "igor@example.com"
            age = 25
            allure.attach(f"Имя: {name}\nEmail: {email}\nВозраст: {age}", 
                         name="Данные пользователя", 
                         attachment_type=allure.attachment_type.TEXT)
        
        with allure.step('Добавление пользователя в БД'):
            user_id = await db_manager.add_user(name, email, age)
        
        with allure.step('Проверка ID добавленного пользователя'):
            assert user_id > 0, "ID пользователя должен быть больше 0"
            allure.attach(str(user_id), name="ID пользователя", attachment_type=allure.attachment_type.TEXT)
        
        with allure.step('Получение пользователя из БД'):
            user = await db_manager.get_user_by_id(user_id)
        
        with allure.step('Проверка данных пользователя'):
            assert user is not None, "Пользователь должен быть найден"
            assert user["name"] == name, f"Имя должно быть '{name}'"
            assert user["email"] == email, f"Email должен быть '{email}'"
            assert user["age"] == age, f"Возраст должен быть {age}"
            allure.attach(str(user), name="Полученный пользователь", attachment_type=allure.attachment_type.JSON)
    
    @pytest.mark.asyncio
    @allure.title('Тест добавления нескольких пользователей')
    async def test_add_multiple_users(self, db_manager, event_loop):
        """
        Тест проверяет добавление нескольких пользователей
        
        Args:
            db_manager: Фикстура менеджера БД
            event_loop: Фикстура цикла событий pytest-asyncio
        """
        with allure.step('Подготовка списка пользователей'):
            users_data = [
                ("Игорь", "igor@example.com", 25),
                ("Наташа", "natasha@example.com", 23),
                ("Алексей", "alex@example.com", 30)
            ]
            allure.attach(str(users_data), name="Список пользователей", attachment_type=allure.attachment_type.TEXT)
        
        with allure.step('Добавление пользователей в БД'):
            user_ids = []
            for name, email, age in users_data:
                user_id = await db_manager.add_user(name, email, age)
                user_ids.append(user_id)
        
        with allure.step('Проверка количества добавленных пользователей'):
            assert len(user_ids) == 3, "Должно быть добавлено 3 пользователя"
            allure.attach(str(user_ids), name="ID пользователей", attachment_type=allure.attachment_type.TEXT)
        
        with allure.step('Получение всех пользователей из БД'):
            all_users = await db_manager.get_all_users()
        
        with allure.step('Проверка количества пользователей в БД'):
            assert len(all_users) == 3, "В БД должно быть 3 пользователя"
            allure.attach(str(all_users), name="Все пользователи", attachment_type=allure.attachment_type.JSON)
    
    @pytest.mark.asyncio
    @allure.title('Тест получения несуществующего пользователя')
    async def test_get_nonexistent_user(self, db_manager, event_loop):
        """
        Тест проверяет получение несуществующего пользователя
        
        Args:
            db_manager: Фикстура менеджера БД
            event_loop: Фикстура цикла событий pytest-asyncio
        """
        with allure.step('Попытка получить пользователя с несуществующим ID'):
            nonexistent_id = 9999
            user = await db_manager.get_user_by_id(nonexistent_id)
            allure.attach(str(nonexistent_id), name="Запрошенный ID", attachment_type=allure.attachment_type.TEXT)
        
        with allure.step('Проверка, что пользователь не найден'):
            assert user is None, "Пользователь не должен быть найден"
            allure.attach("Пользователь не найден (ожидаемый результат)", 
                         name="Результат", 
                         attachment_type=allure.attachment_type.TEXT)
    
    @pytest.mark.asyncio
    @allure.title('Тест удаления пользователя из БД')
    async def test_delete_user_from_database(self, db_manager, event_loop):
        """
        Тест проверяет удаление пользователя из БД
        
        Args:
            db_manager: Фикстура менеджера БД
            event_loop: Фикстура цикла событий pytest-asyncio
        """
        with allure.step('Добавление пользователя для последующего удаления'):
            user_id = await db_manager.add_user("Тестовый", "test@example.com", 20)
            allure.attach(str(user_id), name="ID добавленного пользователя", attachment_type=allure.attachment_type.TEXT)
        
        with allure.step('Проверка, что пользователь существует'):
            user = await db_manager.get_user_by_id(user_id)
            assert user is not None, "Пользователь должен существовать"
        
        with allure.step('Удаление пользователя'):
            deleted = await db_manager.delete_user(user_id)
            assert deleted is True, "Удаление должно быть успешным"
        
        with allure.step('Проверка, что пользователь удален'):
            user = await db_manager.get_user_by_id(user_id)
            assert user is None, "Пользователь должен быть удален"
            allure.attach("Пользователь успешно удален", name="Результат", attachment_type=allure.attachment_type.TEXT)
    
    @pytest.mark.asyncio
    @allure.title('Тест уникальности email в БД')
    async def test_unique_email_constraint(self, db_manager, event_loop):
        """
        Тест проверяет ограничение уникальности email
        
        Args:
            db_manager: Фикстура менеджера БД
            event_loop: Фикстура цикла событий pytest-asyncio
        """
        with allure.step('Добавление первого пользователя'):
            email = "unique@example.com"
            await db_manager.add_user("Пользователь1", email, 25)
            allure.attach(email, name="Email", attachment_type=allure.attachment_type.TEXT)
        
        with allure.step('Попытка добавить второго пользователя с тем же email'):
            with pytest.raises(Exception) as exc_info:
                await db_manager.add_user("Пользователь2", email, 30)
        
        with allure.step('Проверка, что возникло исключение'):
            assert exc_info.value is not None, "Должно быть выброшено исключение"
            allure.attach(
                str(exc_info.value),
                name="Информация об исключении",
                attachment_type=allure.attachment_type.TEXT
            )
