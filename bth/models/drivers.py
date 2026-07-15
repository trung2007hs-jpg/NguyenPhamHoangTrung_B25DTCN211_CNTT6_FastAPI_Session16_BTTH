from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import  relationship
from database import Base

class Driver(Base):
    __tablename__ = 'drivers'
    id = Column(Integer, primary_key=True, autoincrement=True)
    full_name = Column(String(100), nullable=False)
    status = Column(String(20), default='ACTIVE')
    fleet_id = Column(Integer, ForeignKey('fleets.id'))
    
    fleet = relationship(
        'Fleet',
        back_populates='drivers',
        uselist=False  
    )
    
    bookings = relationship(
        'Booking',
        back_populates='driver',
    )
    
    car = relationship(
        'Car',
        back_populates='driver',
        secondary='bookings'
    )
