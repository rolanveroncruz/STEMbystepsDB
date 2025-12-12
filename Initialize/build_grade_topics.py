import json
import os
from google import genai
from dotenv import load_dotenv
from prompts.get_grades_topics import GET_GRADES_TOPICS
from google.genai import types
from models.pyGrade import MathK12


def main():
	load_dotenv()
	api_key=os.getenv("GEMINI_API_KEY")
	model_id = os.getenv("GEMINI_MODEL_ID")
	client = genai.Client(api_key=api_key)
	response = client.models.generate_content(
		model=model_id,
		contents=GET_GRADES_TOPICS,
		config=types.GenerateContentConfig(
			response_mime_type="application/json",
			response_schema=MathK12
		),
	)
	# json_response = extract_json(response)
	json_response = json.loads(response.text)
	print(json.dumps(json_response, indent=4))
	with open('output/grades_topics.json', 'w') as f:
		json.dump(json_response, f, indent=4)
	print("File saved successfully")






if __name__ == "__main__":
	main()