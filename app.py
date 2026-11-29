from flask import Flask, render_template, request, session, redirect, url_for
from werkzeug.security import generate_password_hash, check_password_hash
from lib.tea_repository import TeaRepository
from lib.user_repository import UserRepository
from lib.rating_repository import RatingRepository
from lib.database_connection import get_flask_database_connection
from datetime import datetime, date
from zoneinfo import ZoneInfo
from pathlib import Path
import os

app = Flask(__name__)
app.secret_key=os.environ["SECRET_KEY"]

def get_unlocked_day():
    # today = datetime.now(ZoneInfo("Europe/London").date())
    # advent_start = date(2026, 12, 1)

    # dats_passed = today - advent_start.days + 1

    # return max(0, min(days_passed, 25))
    return 25

@app.route("/")
def home():
    if "user_id" not in session:
        return redirect(url_for("login"))

    days = range(1, 26)
    unlocked_day = get_unlocked_day()

    return render_template(
        "index.html",
        days=days,
        unlocked_day=unlocked_day
    )

@app.route("/day/<int:day>", methods=["GET"])
def show_day(day):
    if "user_id" not in session:
        return redirect(url_for("login"))

    if day < 1 or day > get_unlocked_day():
        return redirect(url_for("home"))

    connection = get_flask_database_connection(app)

    tea_repository = TeaRepository(connection)
    rating_repository = RatingRepository(connection)

    teas = tea_repository.find_by_day(day)

    ratings = {}
    other_ratings = {}
    averages = {}

    for tea in teas:
        ratings[tea.id] = rating_repository.find_by_user_and_tea(
            session["user_id"], tea.id)

        other_ratings[tea.id] = rating_repository.find_other_ratings(
            tea.id, session["user_id"])

        averages[tea.id] = rating_repository.average_rating(
            tea.id)
        
    edit_tea_id = request.args.get("edit", type=int)

    tea_image, taste_image = get_tea_images(day)

    return render_template(
        "day.html",
        day=day,
        teas=teas,
        ratings=ratings,
        other_ratings=other_ratings,
        averages=averages,
        edit_tea_id=edit_tea_id,
        tea_image=tea_image,
        taste_image=taste_image
    )

@app.route("/register", methods=['GET', 'POST'])
def register():
    if request.method == "GET":
        return render_template("register.html")

    username = request.form["username"].strip()
    password = request.form["password"]
    confirm_password = request.form["confirm_password"]

    connection = get_flask_database_connection(app)
    repository = UserRepository(connection)

    if not username:
        return render_template("register.html", error="Enter a username")

    if repository.find_by_username(username):
        return render_template("register.html", error="User already exists")

    if len(password) < 8:
        return render_template("register.html", error="Password must me at least 8 characters")

    if password != confirm_password:
        return render_template("register.html", error="Passwords do not match")

    password_hash = generate_password_hash(password)

    repository.add(username, password_hash)

    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html")

    username = request.form["username"]
    password = request.form["password"]

    connection = get_flask_database_connection(app)
    repository = UserRepository(connection)

    user = repository.find_by_username(username)

    if user and check_password_hash(user.password_hash, password):
        session.clear()
        session["user_id"] = user.user_id
        session["username"] = user.username

        return redirect(url_for("home"))

    return render_template(
        "login.html",
        error="Incorrect username or password"
    )

@app.route("/tea/<int:tea_id>/rating", methods=["POST"])
def save_rating(tea_id):
    if "user_id" not in session:
        return redirect(url_for("login"))

    connection = get_flask_database_connection(app)

    rating_repository = RatingRepository(connection)
    tea_repository = TeaRepository(connection)

    tea = tea_repository.find(tea_id)

    if tea is None:
        return "Tea not found", 404

    if tea.day > get_unlocked_day():
        return "This advent door is still locked", 403

    user_id = session["user_id"]

    try:
        flavour = float(request.form["flavour"])
        smell = float(request.form["smell"])
        strength = float(request.form["strength"])
        overall = float(request.form["overall"])
    except (ValueError, KeyError):
        return "Invalid rating", 400

    allowed_ratings = [i / 2 for i in range(11)]

    if any(score not in allowed_ratings for score in
           [flavour, smell, strength, overall]):
        return "Invalid rating", 400

    comment = request.form.get("comment", "")

    existing_rating = rating_repository.find_by_user_and_tea(
        user_id, tea_id
    )

    if existing_rating:
        rating_repository.update(
            existing_rating.rating_id,
            flavour,
            smell,
            strength,
            overall,
            comment
        )

    else:
        rating_repository.create(
            user_id,
            tea_id,
            flavour,
            smell,
            strength,
            overall,
            comment
        )

    return redirect(url_for("show_day", day=tea.day))

@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("login"))

def get_tea_images(day):
    static_folder = Path(app.static_folder)

    tea_images = list(
        (static_folder / "teas").glob(f"{day}_*")
    )

    if tea_images:
        tea_image = f"teas/{tea_images[0].name}"
    else:
        tea_image = None

    taste_image = f"tastes_like/{day}_tl.png"

    if not (static_folder / taste_image).exists():
        taste_image = None

    return tea_image, taste_image

if __name__ == "__main__":
    app.run(debug=True)