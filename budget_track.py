import json
import os
from datetime import datetime
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)
FILENAME = "expenses.json"

def load_expenses():
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as file:
            try:
                return json.load(file)
            except json.JSONDecodeError:
                return []
    return []

def save_expenses(expenses):
    with open(FILENAME, "w") as file:
        json.dump(expenses, file, indent=4)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/expenses", methods=["GET"])
def get_expenses():
    return jsonify(load_expenses())

@app.route("/api/expenses", methods=["POST"])
def add_expense():
    data = request.json
    expenses = load_expenses()
    
    new_expense = {
        "amount": float(data.get("amount", 0)),
        "category": data.get("category", "General"),
        "note": data.get("note", ""),
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    expenses.append(new_expense)
    save_expenses(expenses)
    return jsonify({"message": "Expense added successfully!", "expense": new_expense})

if __name__ == "__main__":
    app.run(debug=True)