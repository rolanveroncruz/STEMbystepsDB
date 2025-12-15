import json
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types
from sqlalchemy import select
from sqlalchemy.orm import Session
from Initialize.database import engine
from models.Question import Question
from Initialize.models.Grade import Grade, Subject, Topic
from pydantic import BaseModel
from prompts.gen_question import GENERATE_QUESTIONS

class AIQuestion(BaseModel):
	question:str
	answer:str
	difficulty:str

class AIQuestions(BaseModel):
	questions:list[AIQuestion]

def generate_questions(client, model_id, grade: Grade, subject: Subject, topic:Topic):
	print(f"Generating questions for grade: {grade.name}, subject: {subject.name}, topic: {topic.name}")
	response = client.models.generate_content(
		model=model_id,
		contents=GENERATE_QUESTIONS(grade.name, subject.name, topic.name),
		config=types.GenerateContentConfig(
			response_mime_type="application/json",
			response_schema=AIQuestions
		),
	)
	if response.parsed:
		json_response = response.parsed
		for question in json_response.questions:
			print(question.question)
	else:
		data =json.loads(response.text)
		print(data["error"]["message"])


def main():
	rows = 0
	load_dotenv()
	api_key=os.getenv("GEMINI_API_KEY")
	model_id = os.getenv("GEMINI_MODEL_ID")
	client = genai.Client(api_key=api_key)
	with Session(engine) as session:
		grades = session.scalars(select(Grade)).all()
		for grade in grades:
			stmt = select(Subject).where(Subject.grade_id == grade.id)
			subjects = session.scalars(stmt).all()
			for subject in subjects:
				stmt = select(Topic).where(Topic.subject_id == subject.id)
				topics = session.scalars(stmt).all()
				for topic in topics:
					generate_questions(client,model_id, grade, subject, topic)


if __name__ == "__main__":
	main()