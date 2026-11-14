from flask import Blueprint

expenses_bp = Blueprint("expenses", __name__)

@expenses_bp.route("/expenses")
def list_expenses():
    return "List page (P3 will build this)"

@expenses_bp.route("/add")
def add():
    return "Add page (P3 will build this)"

@expenses_bp.route("/delete/<int:expense_id>", methods=["POST"])
def delete(expense_id):
    return "delete"

@expenses_bp.route("/edit/<int:expense_id>")
def edit(expense_id):
    return "edit"