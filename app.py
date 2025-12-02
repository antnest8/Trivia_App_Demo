from flask import Flask
import requests as rq
from flask_sqlalchemy import SQLAlchemy
import json

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///trivia.db'
db = SQLAlchemy(app)

class Question(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    q_type = db.Column(db.String(100))
    difficulty = db.Column(db.String(100))
    category = db.Column(db.String(100))
    question_text = db.Column(db.String(500))
    choices = db.Column(db.JSON, nullable=False)
    correct_answer = db.Column(db.String(100), nullable=False)
    guess=db.Column(db.String(100))


@app.route('/')
def index():
    print(pull_questions('hard', 21))
    questions = db.session.execute(db.select(Question)).all()
    for row in questions:
        print(row.Question.question_text)
    return "Hello World"


def pull_questions(diff, cat):
    base_url = "https://opentdb.com/api.php?"
    other_query = "amount=10&type=multiple"
    config_query = f"&difficulty={diff}&category={cat}"
    response = rq.get(base_url + other_query + config_query).json()
    return parse_questions(response)


def parse_questions(response):
    if response['response_code'] == 0:
        for question in response['results']:
            answers = question['incorrect_answers'] + [question['correct_answer']]
            new_question = Question(
                q_type=question['type'],
                difficulty=question['difficulty'],
                category=question['category'],
                question_text=question['question'],
                choices=answers,
                correct_answer=question['correct_answer']
            )
            db.session.add(new_question)
        db.session.commit()
        return 0
    else:
        raise Exception("Request Failed")
    

if __name__ == "__main__":
    app.run(debug=True)