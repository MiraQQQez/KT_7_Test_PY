"""
Модуль для работы с базой данных SQLite через aiosqlite
"""
import aiosqlite
from typing import Optional, List, Dict, Any


class AsyncDatabaseManager:
    """Класс для асинхронной работы с базой данных SQLite"""
    
    def __init__(self, db_path: str = ":memory:"):
        """
        Инициализация менеджера БД
        
        Args:
            db_path: Путь к файлу БД (по умолчанию в памяти)
        """
        self.db_path = db_path
        self.connection: Optional[aiosqlite.Connection] = None
    
    async def connect(self) -> None:
        """Установка соединения с БД"""
        self.connection = await aiosqlite.connect(self.db_path)
    
    async def disconnect(self) -> None:
        """Закрытие соединения с БД"""
        if self.connection:
            await self.connection.close()
            self.connection = None
    
    async def create_table(self) -> None:
        """Создание таблицы users для тестирования"""
        if not self.connection:
            raise RuntimeError("Database connection is not established")
        
        await self.connection.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                age INTEGER
            )
        """)
        await self.connection.commit()
    
    async def add_user(self, name: str, email: str, age: int) -> int:
        """
        Добавление нового пользователя в БД
        
        Args:
            name: Имя пользователя
            email: Email пользователя
            age: Возраст пользователя
            
        Returns:
            ID добавленного пользователя
        """
        if not self.connection:
            raise RuntimeError("Database connection is not established")
        
        cursor = await self.connection.execute(
            "INSERT INTO users (name, email, age) VALUES (?, ?, ?)",
            (name, email, age)
        )
        await self.connection.commit()
        return cursor.lastrowid
    
    async def get_user_by_id(self, user_id: int) -> Optional[Dict[str, Any]]:
        """
        Получение пользователя по ID
        
        Args:
            user_id: ID пользователя
            
        Returns:
            Словарь с данными пользователя или None
        """
        if not self.connection:
            raise RuntimeError("Database connection is not established")
        
        cursor = await self.connection.execute(
            "SELECT id, name, email, age FROM users WHERE id = ?",
            (user_id,)
        )
        row = await cursor.fetchone()
        
        if row:
            return {
                "id": row[0],
                "name": row[1],
                "email": row[2],
                "age": row[3]
            }
        return None
    
    async def get_all_users(self) -> List[Dict[str, Any]]:
        """
        Получение всех пользователей
        
        Returns:
            Список словарей с данными пользователей
        """
        if not self.connection:
            raise RuntimeError("Database connection is not established")
        
        cursor = await self.connection.execute(
            "SELECT id, name, email, age FROM users"
        )
        rows = await cursor.fetchall()
        
        return [
            {
                "id": row[0],
                "name": row[1],
                "email": row[2],
                "age": row[3]
            }
            for row in rows
        ]
    
    async def delete_user(self, user_id: int) -> bool:
        """
        Удаление пользователя по ID
        
        Args:
            user_id: ID пользователя
            
        Returns:
            True если пользователь удален, False если не найден
        """
        if not self.connection:
            raise RuntimeError("Database connection is not established")
        
        cursor = await self.connection.execute(
            "DELETE FROM users WHERE id = ?",
            (user_id,)
        )
        await self.connection.commit()
        return cursor.rowcount > 0
