import json
import re

from Initialize.models.pySkill import Skill
from models.pyGrade import MathK12
from sqlalchemy.orm import Session
from database import engine
from models.Grade import Grade, Subject, Topic

def get_numeric_from_name(name:str):
	match = re.search(r'\d+', name)
	if match:
		return int(match.group())
	else:
		return 0


def main():
	session = Session(engine)
	try:
		with open('output/grades_topics.json', 'r') as f:
			grades_topics = json.load(f)
		grades = MathK12.model_validate(grades_topics)
		for grade in grades.curriculum:
			grade_obj = Grade(name=grade.name, numeric_level=get_numeric_from_name(grade.name))
			for skill in grade.skills:
				subject_obj = Subject(name=skill.name)
				for topic in skill.topics:
					topic_obj = Topic(name=topic)
					subject_obj.topics.append(topic_obj)
				grade_obj.subjects.append(subject_obj)
			session.add(grade_obj)
		session.commit()
	except Exception as e:
		print(e)
		session.rollback()
	finally:
		session.close()


if __name__ == "__main__":
	main()