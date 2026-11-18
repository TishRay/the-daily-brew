from flask import Flask, render_template
from lib.tea_repository import TeaRepository
from lib.database_connection import get_flask_database_connection

app = Flask(__name__)

@app.route("/")
def home():
    days = range(1,26)
    return render_template("index.html", days=days)

@app.route("/day/<int:day>", methods=['GET'])
def show_day(day):
    repository = TeaRepository(get_flask_database_connection(app))
    teas = repository.find_by_day(day)
    return render_template('day.html', day=day, teas=teas)



if __name__ == "__main__":
    app.run(debug=True)