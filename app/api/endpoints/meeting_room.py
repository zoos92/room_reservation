from turtle import update

from fastapi import APIRouter, Depends, HTTPException, Query

from sqlalchemy.ext.asyncio import AsyncSession
from app.api.validators import check_meeting_room_exists, check_name_duplicate
from app.core.db import AsyncSessionLocal, get_async_session
from app.crud import meeting_room
from app.crud.meeting_room import meeting_room_crud
from app.models.meeting_room import MeetingRoom
from app.schemas.meeting_room import MeetingRoomBase, MeetingRoomCreate, MeetingRoomDB, MeetingRoomUpdate
from app.schemas.reservation import ReservationDB
from app.crud.reservation import reservation_crud
from app.core.user import current_superuser

router = APIRouter()

@router.post('/', 
             response_model=MeetingRoomDB, 
             response_model_exclude_none=True,
             dependencies=[Depends(current_superuser)]
             )
async def create_new_meeting_room(
    meeting_room: MeetingRoomCreate,
    session: AsyncSession = Depends(get_async_session)
):    
    """Только для суперюзеров."""
    await check_name_duplicate(meeting_room.name, session)
    new_room = await meeting_room_crud.create(meeting_room, session)
    return new_room

@router.get('/',
            response_model=list[MeetingRoomDB],
            response_model_exclude_none=True)
async def get_all_meeting_rooms(session: AsyncSession = Depends(get_async_session)):
    all_rooms : MeetingRoomDB = await meeting_room_crud.get_multi(session) # type: ignore
    return all_rooms 

@router.patch('/{meetingroom_id}',
              response_model=MeetingRoomDB,
              response_model_exclude_none=True,
              dependencies=[Depends(current_superuser)]
              )
async def partially_update_meeting_room(
    meetingroom_id: int,
    obj_in: MeetingRoomUpdate,
    session: AsyncSession = Depends(get_async_session)
):    
    """Только для суперюзеров."""
    meeting_room = await check_meeting_room_exists(meetingroom_id, session)    
    if obj_in is not None:
        await check_name_duplicate(obj_in.name, session)
    meeting_room = await meeting_room_crud.update(meeting_room, obj_in, session)
    return meeting_room

@router.delete('/{meetingroom_id}',
               response_model=MeetingRoomDB,
               response_model_exclude_none=True,
               dependencies=[Depends(current_superuser)])
async def remove_meeting_room(meetingroom_id, session: AsyncSession = Depends(get_async_session)):
    """Только для суперюзеров."""
    meeting_room = await check_meeting_room_exists(meetingroom_id, session)
    await meeting_room_crud.remove(meeting_room, session)
    return meeting_room

@router.get('/{meetingroom_id}/reservations',
            response_model=list[ReservationDB],
            response_model_exclude={'user_id'})
async def get_reservations_for_room(meetingroom_id: int, session: AsyncSession = Depends(get_async_session)):
    await check_meeting_room_exists(meetingroom_id, session)    
    reservations = await reservation_crud.get_future_reservations_for_room(meetingroom_id, session)
    return reservations