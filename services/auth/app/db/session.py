from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.core.config import settings


# Создание движка для подключения к БД
engine = create_engine(settings.DATABASE_URL)

# создание фабрики сессий
SessionLocal = sessionmaker(autocmmit=False, autoflush=False, bind=engine)
