# database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base


class DatabaseManager:
    def __init__(self, connection_string):
        self.engine = create_engine(connection_string)
        self.Session = sessionmaker(bind=self.engine)

    def create_tables(self):
        """Создать все таблицы"""
        Base.metadata.create_all(self.engine)

    def get_session(self):
        """Получить сессию для работы"""
        return self.Session()

    # Методы для работы с пользователями
    def get_or_create_user(self, vk_user_id, **data):
        """Найти или создать пользователя"""
        with self.get_session() as session:
            user = session.query(BotUser).filter_by(vk_user_id=vk_user_id).first()
            if not user:
                user = BotUser(vk_user_id=vk_user_id, **data)
                session.add(user)
                session.commit()
            return user

    def add_favorite(self, user_vk_id, profile_vk_id):
        """Добавить в избранное"""
        with self.get_session() as session:
            user = session.query(BotUser).filter_by(vk_user_id=user_vk_id).first()
            profile = session.query(SearchProfile).filter_by(vk_profile_id=profile_vk_id).first()

            if user and profile:
                favorite = Favorite(user=user, profile=profile)
                session.add(favorite)
                session.commit()

    # ... остальные методы