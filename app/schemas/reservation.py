from datetime import datetime, timedelta
from typing import Optional
from sqlalchemy import Column, ForeignKey, Integer, DateTime

from pydantic import BaseModel, Extra, Field, root_validator, validator

FROM_TIME  = (datetime.now() + timedelta(minutes=10)).strftime('%Y-%m-%d %H:%M')
TO_TIME  = (datetime.now() + timedelta(hours=1)).strftime('%Y-%m-%d %H:%M')

class ReservationBase(BaseModel):
        
    from_reserve: datetime = Field(..., example = FROM_TIME)
    to_reserve: datetime = Field(..., example=TO_TIME)

    class Config:
        extra: Extra.forbid # type: ignore

class ReservationCreate(ReservationBase):    
    meetingroom_id: int
    
    @validator('from_reserve')
    def check_from_reserve_later_than_now(cls, value):
        if value <= datetime.now():
            raise ValueError('Время начала бронирования не может быть раньше текущего времени')
        return value
    
    @root_validator(skip_on_failure=True)
    def check_from_reserve_before_to_reserve(cls, values):
        if values['from_reserve'] >= values['to_reserve']:
            raise ValueError('Время окончания бронирования не может быть раньше начала')
        return values


class ReservationUpdate(ReservationCreate):
    pass

class ReservationDB(ReservationBase):
    id: int
    meetingroom_id: int
    user_id: Optional[int]
    
    class Config:
        orm_mode = True
