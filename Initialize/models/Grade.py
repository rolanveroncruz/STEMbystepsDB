from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from Initialize.database import Base

class Grade(Base):
	__tablename__ = 'grade'
	id = Column(Integer, primary_key=True, index=True)
	name = Column(String)
	numeric_level = Column(Integer)
	subjects = relationship("Subject", back_populates="grade")


class Subject(Base):
	__tablename__ = 'subject'
	id = Column(Integer, primary_key=True, index=True)
	name = Column(String)
	grade_id = Column(Integer, ForeignKey('grade.id'))
	grade = relationship("Grade", back_populates="subjects")
	topics = relationship("Topic", back_populates="subject")


class Topic(Base):
	__tablename__ = 'topic'
	id = Column(Integer, primary_key=True, index=True)
	name = Column(String)
	subject_id = Column(Integer, ForeignKey('subject.id'))
	subject = relationship("Subject", back_populates="topics")
	questions = relationship("Question", back_populates="topic")
