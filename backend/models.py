from sqlalchemy import Column, Integer, String, Float
from database import Base

class Case(Base):
    __tablename__ = "cases"

    id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String)
    amount = Column(Float)
    days_overdue = Column(Integer)
    priority = Column(String)
    assigned_dca = Column(String)
    status = Column(String)
