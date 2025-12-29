# main.py
from database import DatabaseManager

# Подключение к БД
DB_URL = "postgresql://user:password@localhost/vkinder"
db = DatabaseManager(DB_URL)
db.create_tables()  # Создаём таблицы при первом запуске
