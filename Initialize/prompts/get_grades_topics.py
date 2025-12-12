GET_GRADES_TOPICS = """
Based on the Philippine's DepEd curriculum, for each Grade level from 1 to 12, can you give the list of math subjects or topics that should be taught? 
Format it into a json structure, For example
[{ 
	"Grade": 1,
	"Skills":[{
		"Skill Name": "Elementary Math"
		"Skill Topics": ["Whole numbers up to 100", "Addition/Subtraction", "Fractions"...
		]
	}],
{
	"Grade": 7,
	"Skills":[{ 
		"Skill Name": "Foundations of Algebra", 
		"Skill Topics":["Venn diagrams", "union/intersection", "absolute value", "integers", "rational numbers"
		},{
		"Skill Name": "Geometry", 
		"Skill Topics":["Circles", "Triangles", "Quadrilaterals", "Polygons", "Convexity", "Angles", "Sides"
		],{
		"Skill Name": "Basic Statistics",
		"Skill Topics":["Mean", "Median", "Mode", "Standard Deviation", "Variance"
		]
}]
"""