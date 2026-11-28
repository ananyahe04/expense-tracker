from flask import Flask, render_template, request, redirect, url_for, flash, session
from werkzeug.security import generate_password_hash, check_password_hash
from database import init_db, get_db
from datetime import date

app = Flask(__name__)
app.secret_key = "x7Kq9vT2mLp4Wz8RbN3cYe6HdJf1UaS5"
init_db()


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


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        conn = get_db()
        user = conn.execute(
            "SELECT * FROM users WHERE email = ?", (email,)
        ).fetchone()
        conn.close()

        if user is None or not check_password_hash(user["password_hash"], password):
            flash("Invalid email or password.")
            return redirect(url_for("login"))

        session["user_id"] = user["id"]
        session["user_name"] = user["name"]
        return redirect(url_for("dashboard"))

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.")
    return redirect(url_for("login"))


@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        flash("Please log in first.")
        return redirect(url_for("login"))

    conn = get_db()
    rows = conn.execute(
        "SELECT * FROM expenses WHERE user_id = ? ORDER BY date DESC LIMIT 5",
        (session["user_id"],),
    ).fetchall()
    totals = conn.execute(
        "SELECT SUM(amount) AS total, COUNT(*) AS count FROM expenses WHERE user_id = ?",
        (session["user_id"],),
    ).fetchone()
    conn.close()

    return render_template(
        "dashboard.html",
        name=session["user_name"],
        expenses=rows,
        total_spent=totals["total"],
        total_entries=totals["count"],
        today_date=date.today().isoformat(),
    )


@app.route("/expenses")
def expenses():
    if "user_id" not in session:
        flash("Please log in first.")
        return redirect(url_for("login"))

    q = request.args.get("q", "").strip()
    category = request.args.get("category", "")

    query = "SELECT * FROM expenses WHERE user_id = ?"
    params = [session["user_id"]]

    if q:
        query += " AND title LIKE ?"
        params.append("%" + q + "%")

    if category:
        query += " AND category = ?"
        params.append(category)

    query += " ORDER BY date DESC"

    conn = get_db()
    rows = conn.execute(query, params).fetchall()
    conn.close()

    return render_template("expenses.html", expenses=rows)


@app.route("/add", methods=["GET", "POST"])
def add_expense():
    if "user_id" not in session:
        flash("Please log in first.")
        return redirect(url_for("login"))

    if request.method == "POST":
        title = request.form["title"]
        amount = request.form["amount"]
        category = request.form["category"]
        expense_date = request.form["date"]
        note = request.form["note"]

        conn = get_db()
        conn.execute(
            "INSERT INTO expenses (user_id, title, amount, category, date, note) VALUES (?, ?, ?, ?, ?, ?)",
            (session["user_id"], title, amount, category, expense_date, note),
        )
        conn.commit()
        conn.close()

        flash("Expense added.")
        return redirect(url_for("expenses"))

    return render_template("add_expense.html", today_date=date.today().isoformat())


@app.route("/edit/<int:expense_id>", methods=["GET", "POST"])
def edit_expense(expense_id):
    if "user_id" not in session:
        flash("Please log in first.")
        return redirect(url_for("login"))

    conn = get_db()
    expense = conn.execute(
        "SELECT * FROM expenses WHERE id = ? AND user_id = ?",
        (expense_id, session["user_id"]),
    ).fetchone()

    if expense is None:
        conn.close()
        flash("Expense not found.")
        return redirect(url_for("expenses"))

    if request.method == "POST":
        title = request.form["title"]
        amount = request.form["amount"]
        category = request.form["category"]
        expense_date = request.form["date"]
        note = request.form["note"]

        conn.execute(
            "UPDATE expenses SET title = ?, amount = ?, category = ?, date = ?, note = ? WHERE id = ? AND user_id = ?",
            (title, amount, category, expense_date, note, expense_id, session["user_id"]),
        )
        conn.commit()
        conn.close()

        flash("Expense updated.")
        return redirect(url_for("expenses"))

    conn.close()
    return render_template("edit_expense.html", expense=expense)


@app.route("/delete/<int:expense_id>", methods=["POST"])
def delete_expense(expense_id):
    if "user_id" not in session:
        flash("Please log in first.")
        return redirect(url_for("login"))

    conn = get_db()
    conn.execute(
        "DELETE FROM expenses WHERE id = ? AND user_id = ?",
        (expense_id, session["user_id"]),
    )
    conn.commit()
    conn.close()

    flash("Expense deleted.")
    return redirect(url_for("expenses"))


if __name__ == "__main__":
    app.run(debug=True)