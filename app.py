from flask import Flask , render_template, request, redirect, url_for, flash
from werkzeug.security import generate_password_hash, check_password_hash
from database import init_db , get_db

app = Flask(__name__)
app.secret_key = "x7Kq9vT2mLp4Wz8RbN3cYe6HdJf1UaS5"
init_db


@app.route("/")
def home():
    return render_template("home.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]

        if password != confirm_password:
            flash("Passwords do not match.")
            return redirect(url_for("register"))

        password_hash = generate_password_hash(password)

        conn = get_db()
        try:
            conn.execute(
                "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
                (name, email, password_hash),
            )
            conn.commit()
        except Exception:
            conn.close()
            flash("This email is already registered.")
            return redirect(url_for("register"))
        conn.close()

        flash("Registration successful. Please log in.")
        return redirect(url_for("login"))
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

