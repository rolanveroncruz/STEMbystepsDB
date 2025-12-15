"""
This script creates the Question tables.

"""


from Initialize.database import Base, engine
from models.Question import Question

def init_db():
	print("Creating tables....")
	Base.metadata.create_all(engine)
	print("Tables created successfully")


if __name__ == "__main__":
	init_db()
