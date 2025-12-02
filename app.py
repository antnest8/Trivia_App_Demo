from flask import Flask
import requests as rq
from flask_sqlalchemy import SQLAlchemy
import json

app = Flask(__name__)

@app.route('/')
def index():
    pull_questions(None, None)
    return "Hello World"


def pull_questions(diff, cat):
    base_url = "https://opentdb.com/api.php?"
    other_query = "amount=10&type=multiple"
    config_query = f"&difficulty={diff}&category={cat}"
    response = rq.get(base_url + other_query + config_query).json()
    print(response)
    

if __name__ == "__main__":
    #pull_questions('hard', 21)
    app.run(debug=True)