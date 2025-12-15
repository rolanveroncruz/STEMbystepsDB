# STEMByStepsDB

This project aims to create and populate a database of math questions for exercise and homework.

## Initialize
In this folder we have:
- build_grade_topics.py: script to build the grades and topics json, saved in `output/grades_topics.json`
- test_grade_topics.py: script to test the json file
- create_tables.py: script to create the tables (Grade, Subject,Topics) in the database
- insert_grade_topics_to_db.py: script to insert the grades and topics into the database from the json file

## Populate 
In this folder we have:
- g_Q_tables.py: script to create the Question, Source, and SourceDetails table
- gen_Qs_from_topic.py: script to generate the questions from the topics and insert them into the database