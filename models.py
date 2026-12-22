from sqlalchemy import Column, Integer,Text,ForeignKey,String
from db import Base

class User(Base):
    __tablename__="users"
    id=Column(Integer,primary_key=True)
    email=Column(Text(100),unique=True)
    password=Column(Text(100))

class Report(Base):
    __tablename__="reports"
    id=Column(Integer,primary_key=True)
    user_id=Column(Integer,ForeignKey("users.id"))
    resume_text=Column(Text)
    report=Column(Text)