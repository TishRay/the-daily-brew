from flask import Flask, render_template, request, session, redirect, url_for
from werkzeug.security import generate_password_hash, check_password_hash
from lib.tea_repository import TeaRepository
from lib.user_repository import UserRepository
from lib.database_connection import get_flask_database_connection
import os

app = Flask(__name__)
app.secret_key=os.environ["SECRET_KEY"]

@app.route("/")
def home():
    if "user_id" not in session:
        return redirect(url_for("login"))

    days = range(1,26)
    return render_template("index.html", days=days)

@app.route("/day/<int:day>", methods=['GET'])
def show_day(day):
    if "user_id" not in session:
        return redirect(url_for("login"))

    repository = TeaRepository(get_flask_database_connection(app))
    teas = repository.find_by_day(day)
    return render_template('day.html', day=day, teas=teas)

@app.route("/register", methods=['GET', 'POST'])
def refister():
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

@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)