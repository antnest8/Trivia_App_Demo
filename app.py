from flask import Flask, render_template, request, redirect
import requests as rq
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///trivia.db'
db = SQLAlchemy(app)


'''
-----------------------------------------------------------------------------------------------
                                        Database Models
-----------------------------------------------------------------------------------------------
'''
class Question(db.Model):
    __tablename__ = 'question'
    id = db.Column(db.Integer, primary_key=True)
    q_type = db.Column(db.String(100))
    difficulty = db.Column(db.String(100))
    category = db.Column(db.String(100))
    question_text = db.Column(db.String(500))
    choices = db.Column(db.JSON, nullable=False)
    correct_answer = db.Column(db.String(100), nullable=False)
    guess=db.Column(db.String(100))
    game_id = db.Column(db.Integer, db.ForeignKey('game.id'), nullable=False)


class Game(db.Model):
    __tablename__ = 'game'
    id = db.Column(db.Integer, primary_key=True)
    difficulty = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(100), nullable=False)
    points = db.Column(db.Integer)
    questions = db.relationship('Question', backref='game', lazy=True)






'''
-----------------------------------------------------------------------------------------------
                                            Routes
-----------------------------------------------------------------------------------------------
'''
@app.route('/', methods = ['POST', 'GET'])
def index():
    if request.method == 'POST':
        new_game = Game(
            difficulty=request.form['diff'],
            category=request.form['cat']
        )
        db.session.add(new_game)
        db.session.commit()
        failure = pull_questions(new_game)
        if failure:
            pass
        else:
            return redirect('/game')
    else:
        return render_template('start.html')



@app.route('/game', methods = ['POST', 'GET'])
def game_index():
    if request.method == 'POST':
        correct = check_answer(request.form['selected'], request.args.get('question_id'))
        return render_template('grade.html', grade=correct)
    
    else:
        current_game = db.session.execute(db.select(Game).order_by(Game.id.desc())).scalars().first()
        game_id = current_game.id
        unanswered_questions = db.session.execute(db.select(Question).filter(Question.game_id==game_id, Question.guess==None)).scalars().all()
        question = unanswered_questions[0]
        progress = f"{len(current_game.questions) - len(unanswered_questions)}/{len(current_game.questions)}"
        return render_template('baseQuestion.html', question_text=question.question_text, choices=question.choices, question_id=question.id, progress=progress)


'''
-----------------------------------------------------------------------------------------------
                                    Server Functions
-----------------------------------------------------------------------------------------------
'''
#GETs raw data from trivia api. calls @parse_questions
def pull_questions(game):
    base_url = "https://opentdb.com/api.php?"
    other_query = "amount=10&type=multiple"
    config_query = f"&difficulty={game.difficulty}&category={game.category}"
    response = rq.get(base_url + other_query + config_query).json()
    return parse_questions(response, game)


#keeping the long parsing code into it's own function and loop
def parse_questions(response, game):
    if response['response_code'] == 0:
        for question in response['results']:
            answers = question['incorrect_answers'] + [question['correct_answer']]
            new_question = Question(
                q_type=question['type'],
                difficulty=question['difficulty'],
                category=question['category'],
                question_text=question['question'],
                choices=answers,
                correct_answer=question['correct_answer'],
                game=game
            )
            db.session.add(new_question)
        db.session.commit()
        return 0
    else:
        return 1
    

#handles the logic for submiting answers
def check_answer(selected, question_id):
    question = db.session.execute(db.select(Question).filter(Question.id==question_id)).scalars().first()
    question.guess = selected
    db.session.commit()
    if selected == question.correct_answer:
        return "Correct!"
    else:
        return "Incorrect! Correct answer was " + question.correct_answer


if __name__ == "__main__":
    app.run(debug=True)