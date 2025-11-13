from sqlalchemy.orm import sessionmaker, declarative_base,relationship
from sqlalchemy import Column, Integer, String, DateTime,Float,ForeignKey
from datetime import datetime
from db.connection import *
# Define the base class for declarative mapping
Base = declarative_base()

engine =get_postgres_connection()
# Define the mapped class
class Robot(Base):
    __tablename__ = 'robots_table'

    # Define columns to match your database schema
    id = Column(String, primary_key=True)
    name = Column(String)
    status = Column(String)
    last_seen = Column(DateTime)
    telemetry_records = relationship(
        "Telemetry",
        back_populates="robot",
        order_by="Telemetry.ts.desc()"  # Orders the records by most recent
    )
class Telemetry(Base):
    __tablename__ = 'telemetry'
    id = Column(Integer, primary_key=True, autoincrement=True)
    robot_id = Column(String, ForeignKey('robots_table.id'))
    battery_pct = Column(Integer)
    temp_c = Column(Float)
    latitude=Column(Float)
    longitude = Column(Float)
    ts = Column(DateTime)
    robot = relationship("Robot", back_populates="telemetry_records")

Base.registry.configure()
Session = sessionmaker(bind=engine)
session = Session()