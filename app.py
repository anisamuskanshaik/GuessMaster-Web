from flask import Flask, render_template, request, session
import random

app = Flask(__name__)
app.secret_key = "guessmaster_secret_key"


# ---------------- HOME PAGE ---------------- #

@app.route("/")
def home():
    return render_template("index.html")


# ---------------- START GAME ---------------- #

@app.route("/game", methods=["POST"])
def game():

    player_name = request.form.get("player_name")
    difficulty = request.form.get("difficulty")

    # Difficulty Settings
    if difficulty == "Easy":
        max_number = 50
        attempts = 5

    elif difficulty == "Medium":
        max_number = 100
        attempts = 5

    else:
        max_number = 200
        attempts = 3

    random_number = random.randint(1, max_number)

    # Save values in session
    session["player_name"] = player_name
    session["difficulty"] = difficulty
    session["number"] = random_number
    session["attempts"] = attempts
    session["total_attempts"] = attempts
    session["score"] = 100
    session["max_number"] = max_number

    return render_template(
        "game.html",
        player_name=player_name,
        difficulty=difficulty,
        max_number=max_number,
        attempts=attempts,
        total_attempts=attempts,
        score=100,
        progress=100,
        message="",
        game_over=False
    )


# ---------------- CHECK GUESS ---------------- #

@app.route("/check_guess", methods=["POST"])
def check_guess():

    guess = int(request.form.get("guess"))

    number = session["number"]
    attempts = session["attempts"]
    total_attempts = session["total_attempts"]
    score = session["score"]

    player_name = session["player_name"]
    difficulty = session["difficulty"]
    max_number = session["max_number"]

    # Reduce attempts
    attempts -= 1
    session["attempts"] = attempts

    # Reduce score only for wrong guess
    if guess != number:
        score -= 20

    if score < 0:
        score = 0

    session["score"] = score

    progress = (attempts / total_attempts) * 100

    game_over = False

    # Check Result
    if guess == number:
        message = "🎉 Congratulations! You guessed the correct number."
        game_over = True

    elif attempts == 0:
        message = f"❌ Game Over! The correct number was {number}."
        game_over = True

    elif guess < number:
        message = "📉 Too Low! Try a Bigger Number."

    else:
        message = "📈 Too High! Try a Smaller Number."

    return render_template(
        "game.html",
        player_name=player_name,
        difficulty=difficulty,
        max_number=max_number,
        attempts=attempts,
        total_attempts=total_attempts,
        score=score,
        progress=progress,
        message=message,
        game_over=game_over
    )


# ---------------- RUN APPLICATION ---------------- #

if __name__ == "__main__":
    app.run(debug=True)