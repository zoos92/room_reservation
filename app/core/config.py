from typing import Optional

from pydantic import BaseSettings, EmailStr


class Settings(BaseSettings):

    app_author: str
    db_url: str = 'postgres://login:password@127.0.0.1:5432/room_reservation'
    path: str
    app_title: str = 'Бронирование переговорок'
    description: str = 'Сервис по бронированию переговорок'
    database_url: str
    secret: str = 'SECRET'
    first_superuser_email: Optional[EmailStr] = None
    first_superuser_password: Optional[str] = None

    class Config:
        env_file = '.env'

settings = Settings() # type: ignore