from sqlalchemy import Column, Integer, String, DateTime, JSON, func
from app.db import Base

class Event(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    visitorid = Column(String(128), index=True)
    event = Column(String(32), index=True)  # view, addtocart, transaction
    itemid = Column(String(128), index=True)
    transactionid = Column(String(128), nullable=True)
