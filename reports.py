from flask import Blueprint

reports_bp = Blueprint("reports", __name__)

@reports_bp.route("/summary")
def summary():
    return "Summary page (P4 will build this)"

@reports_bp.route("/search")
def search():
    return "Search page (P4 will build this)"