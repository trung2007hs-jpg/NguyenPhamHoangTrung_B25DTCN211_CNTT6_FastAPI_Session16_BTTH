from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Car(Base):
    __tablename__ = 'cars'
    id = Column(Integer, primary_key=True, autoincrement=True)
    license_plate  = Column(String(20), nullable=False)
    status = Column(String(20), default='AVAILABLE')
    
    bookings = relationship(
        'Booking',
        back_populates='car',
    )
    
    driver = relationship(
        'Driver',
        back_populates='car',
        secondary='bookings'        
    )