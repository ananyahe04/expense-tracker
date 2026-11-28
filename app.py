from flask import Flask , render_template
from database import init_db

app = Flask(__name__)
init_db


@app.route("/")
def home():
    return render_template("home.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/register")
def register():
    return render_template("register.html")

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/expenses")
def expenses():
    return render_template("expenses.html")

@app.route("/add")
def add_expense():
    return render_template("add_expense.html")

@app.route("/edit")
def edit_expense():
    return render_template("edit_expense.html")

if __name__ == "__main__":
    app.run(debug=True)

