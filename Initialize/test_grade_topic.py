import json
from models.pyGrade import MathK12

def main():
	with open('output/grades_topics.json', 'r') as f:
		grades_topics = json.load(f)
	grades = MathK12.model_validate(grades_topics)
	for grade in grades.curriculum:
		print(grade.name)
		for skill in grade.skills:
			print(f"******{skill.name}*****")
			for topic in skill.topics:
				print (f"{grade.name}:{topic}")


if __name__ == "__main__":
	main()