from flask import Flask, render_template
import database
from expenses import expenses_bp
from reports import reports_bp

app = Flask(__name__)
app.secret_key = "change-this-later"

app.register_blueprint(expenses_bp)
app.register_blueprint(reports_bp)


@app.route("/")
def home():
    all_expenses = database.get_all_expenses()
    total = sum(e["amount"] for e in all_expenses)
    recent = all_expenses[:5]
    return render_template("index.html", total=total, recent=recent)


if __name__ == "__main__":
    database.init_db()
    app.run(debug=True)