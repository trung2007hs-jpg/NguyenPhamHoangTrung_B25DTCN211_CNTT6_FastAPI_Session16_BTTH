from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Booking(Base):
    __tablename__ = 'bookings'
    id = Column(Integer, primary_key=True, autoincrement=True)
    driver_id = Column(Integer, ForeignKey('drivers.id'))
    car_id = Column(Integer, ForeignKey('cars.id'))
    
    driver = relationship(
        'Driver',
        back_populates='bookings',
        uselist=False  
    )

    car = relationship(
        'Car',
        back_populates='bookings',
        uselist=False  
    )