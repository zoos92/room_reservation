from datetime import datetime
from typing import Optional, Sequence
from sqlalchemy import and_, select, or_
from sqlalchemy.ext.asyncio import AsyncSession
from app.crud.base import CRUDBase
from app.models.reservation import Reservation
from app.models.user import User
from app.schemas.reservation import ReservationDB

NOW_TIME  = datetime.now().strftime('%d.%m.%Y %H:%M')

class CRUDReservation(CRUDBase):

    async def get_reservations_at_the_same_time(
            self,
            *,
            from_reserve: datetime,
            to_reserve: datetime,
            meetingroom_id: int,
            reservation_id: Optional[int] = None,
            session: AsyncSession
    ) -> list[Reservation]:
        
        select_stmt = select(Reservation).where(
                Reservation.meetingroom_id == meetingroom_id,
                and_(
                    from_reserve <= Reservation.to_reserve,
                    to_reserve >= Reservation.from_reserve
                )
            )
        
        if reservation_id is not None:
            select_stmt = select_stmt.where(Reservation.id != reservation_id) # type: ignore

        reservations = await session.execute(select_stmt)
        # result = await session.execute(select(Reservation).where(and_(or_(or_(and_(to_reserve >= Reservation.from_reserve, to_reserve <= Reservation.to_reserve),(and_(from_reserve <= Reservation.to_reserve, from_reserve >= Reservation.from_reserve))),and_(Reservation.from_reserve >= from_reserve, Reservation.to_reserve <= to_reserve)),meetingroom_id == Reservation.meetingroom_id)))
        reservations = reservations.scalars().all()
        return reservations
    
    async def get_future_reservations_for_room(self, room_id: int, session: AsyncSession) -> list[Reservation]:
        select_res = select(Reservation).where(room_id == Reservation.meetingroom_id, 
                        Reservation.to_reserve > NOW_TIME)
        reserved = await session.execute(select_res)
        reserved = reserved.scalars().all()
        return reserved

    async def get_by_user(self, user: User, session: AsyncSession) -> list[Reservation]:
        reservations = await session.execute(select(Reservation).
                                      where(Reservation.user_id == user.id))
        return reservations.scalars().all() # type: ignore
    
reservation_crud = CRUDReservation(Reservation)
