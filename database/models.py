from sqlalchemy import (
   Integer, BigInteger,
   String,
   Boolean,
   Date,Time,
   ForeignKey,
)
from sqlalchemy.orm import (
   DeclarativeBase,
   Mapped, mapped_column
)


class Base(DeclarativeBase):
   pass


class User(Base):
   '''Model user'''
   __tablename__='users'
   id: Mapped[int] = mapped_column(primary_key=True)
   user_tg_id: Mapped[int] = mapped_column(BigInteger)
   name: Mapped[str] = mapped_column(String(50))
   phone_number: Mapped[str] = mapped_column(String(20))

class Master(Base):
   '''Model master'''
   __tablename__='masters'
   id: Mapped[int] = mapped_column(primary_key=True)
   full_name: Mapped[str] = mapped_column(String(150))
   phone_number: Mapped[str] = mapped_column(String(20))
   status: Mapped[bool] = mapped_column(Boolean,default=True)

class Service(Base):
   '''Model services'''
   __tablename__='services'
   id: Mapped[int] = mapped_column(primary_key=True)
   name: Mapped[str] = mapped_column(String(100))
   price: Mapped[int] = mapped_column(Integer)
   duration: Mapped[int] = mapped_column(Integer)   

class Appointment(Base):
   '''Model reservation'''
   __tablename__='appointments'
   id: Mapped[int] = mapped_column(primary_key=True)
   user_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
   service_id: Mapped[int] = mapped_column(ForeignKey('services.id'))
   master_id: Mapped[int] = mapped_column(ForeignKey('masters.id'))
   date: Mapped[Date] = mapped_column(Date)
   time: Mapped[Time] = mapped_column(Time)
   status: Mapped[str] = mapped_column(String(30),default='active')   

class MasterService(Base):
   '''Master-Service relationship model'''
   __tablename__='master_services'
   id: Mapped[int] = mapped_column(primary_key=True)
   master_id: Mapped[int] = mapped_column(ForeignKey('masters.id'))
   service_id: Mapped[int] = mapped_column(ForeignKey('services.id'))
