from pydantic import BaseModel
from Initialize.models.pySkill import Skill

class MathK12(BaseModel):
	curriculum:list[Grade]

class Grade(BaseModel):
	name:str
	skills:list[Skill]



