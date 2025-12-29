# models.py
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, JSON, UniqueConstraint
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()


class BotUser(Base):
    """Пользователь бота (кто ищет знакомства)"""
    __tablename__ = 'bot_users'

    id = Column(Integer, primary_key=True)
    vk_user_id = Column(Integer, unique=True, nullable=False)  # ID в ВК
    first_name = Column(String(100))
    last_name = Column(String(100))
    city = Column(String(100))
    age = Column(Integer)
    sex = Column(Integer)  # 1-жен, 2-муж
    last_search_params = Column(JSON)  # {'age_from': 20, 'age_to': 30, 'sex': 1}

    # Связи
    favorites = relationship("Favorite", back_populates="user")
    blacklist = relationship("Blacklist", back_populates="user")


class SearchProfile(Base):
    """Найденные кандидаты для знакомств"""
    __tablename__ = 'search_profiles'

    id = Column(Integer, primary_key=True)
    vk_profile_id = Column(Integer, unique=True, nullable=False)  # ID кандидата в ВК
    first_name = Column(String(100))
    last_name = Column(String(100))
    city = Column(String(100))
    profile_link = Column(String(255))  # https://vk.com/id123
    photos = Column(JSON)  # [{"photo_id": "123_456", "likes": 150, "link": "..."}]
    is_closed = Column(Boolean, default=False)

    # Связи
    favorites = relationship("Favorite", back_populates="profile")
    blacklists = relationship("Blacklist", back_populates="profile")


class Favorite(Base):
    """Избранные кандидаты"""
    __tablename__ = 'favorites'

    id = Column(Integer, primary_key=True)
    bot_user_id = Column(Integer, ForeignKey('bot_users.id', ondelete='CASCADE'))
    profile_id = Column(Integer, ForeignKey('search_profiles.id', ondelete='CASCADE'))
    added_at = Column(DateTime, default=datetime.utcnow)

    # Уникальная пара пользователь-кандидат
    __table_args__ = (UniqueConstraint('bot_user_id', 'profile_id', name='unique_favorite'),)

    # Связи
    user = relationship("BotUser", back_populates="favorites")
    profile = relationship("SearchProfile", back_populates="favorites")


class Blacklist(Base):
    """Чёрный список"""
    __tablename__ = 'blacklist'

    id = Column(Integer, primary_key=True)
    bot_user_id = Column(Integer, ForeignKey('bot_users.id', ondelete='CASCADE'))
    profile_id = Column(Integer, ForeignKey('search_profiles.id', ondelete='CASCADE'))
    added_at = Column(DateTime, default=datetime.utcnow)

    # Уникальная пара пользователь-кандидат
    __table_args__ = (UniqueConstraint('bot_user_id', 'profile_id', name='unique_blacklist'),)

    # Связи
    user = relationship("BotUser", back_populates="blacklist")
    profile = relationship("SearchProfile", back_populates="blacklists")