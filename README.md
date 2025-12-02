

--------------------How to Run---------------------
1. download/copy repository from Github
2. run "pip install -r requirements.txt"
3. instantiate the datebase by running "flask shell" and then "from app import db" then "db.create_all()"
4. run the application (app.py)
5. interact with the app on localhosted port (usually localhost:5000)


--------------------Notes-----------------
This is a small unfinished trivia app made in under 4 hours. 
Since this app is unfinished you will notice there is no end-screen/logic
the game will simply crash once running out of the 10 questions each game. 
No AI was used for writing code. 


------------------Future-Development----------------
1. Create end-game logic, allowing replayability
2. changing category input on start screen to dropdown menue
3. write the style.css file to correctly position elements with more interactive buttons
4. Write Unit-tests before further development
5. Add a score and "grading" logic for the end
6. Ability to save score to a leaderboard
7. 