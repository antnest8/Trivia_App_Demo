from flask import Flask, url_for, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

@app.route('/')
def index():
    return "Hello World"


if __name__ == "__main__":
    app.run(debug=True)