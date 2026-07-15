from typing import Optional

from app.core.db import AsyncSessionLocal
from pydantic import BaseModel, Field, validator

class MeetingRoomBase(BaseModel):
    name: Optional[str] = Field(None, min_length=1,max_length=100)
    description: Optional[str]

class MeetingRoomCreate(MeetingRoomBase):
    name: str = Field(None, min_length=1,max_length=100)

    # @validator('name')
    # def not_empty_name(cls, value: str) -> str:
    #     if not value.isalpha():
    #         raise ValueError('Не должно быть пустым и должно содержать только буквы')
    #     return value

class MeetingRoomDB(MeetingRoomCreate):
    id: int

    class Config:
        orm_mode = True

class MeetingRoomUpdate(MeetingRoomBase):
    # pass
    @validator('name')
    def not_empty_name(cls, value: str):
        if value is None:
            raise ValueError('Не может быть null')
        return value
# class IncomingMessage(BaseModel):
#     title: str = 'У этого сообщения нет заголовка'
#     body: str
#     contacts: Optional[str]
#     secret_hash: str

# class OutgoingMessage(BaseModel):
#     title: Optional[str]
#     body: Optional[str]
#     contacts: Optional[str]