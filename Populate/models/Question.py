from sqlalchemy import Column, Integer, String, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from Initialize.database import Base

from Initialize.models.Grade import Topic

class SourceDetails(Base):
	__tablename__ = 'source_details'
	id = Column(Integer, primary_key=True, index=True)
	source_id = Column(Integer, ForeignKey('source.id'))
	source = relationship("Source", back_populates="details")


class Source(Base):
	__tablename__ = 'source'
	id = Column(Integer, primary_key=True, index=True)
	name = Column(String)
	details = relationship("SourceDetails", back_populates="source")
	questions = relationship("Question", back_populates="source")

class Question(Base):
	__tablename__ = 'question'
	id = Column(Integer, primary_key=True, index=True)
	question = Column(String)
	source_id = Column(Integer, ForeignKey('source.id'))
	source = relationship("Source", back_populates="questions")
	topic_id = Column(Integer, ForeignKey('topic.id'))
	topic = relationship("Topic", back_populates="questions")
	answer = Column(String)
	answer_type = Column(String)
	validated = Column(Boolean)