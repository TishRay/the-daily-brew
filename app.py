from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    days = range(1,26)
    return render_template("index.html", days=days)

if __name__ == "__main__":
    app.run(debug=True)


