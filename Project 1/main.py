from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():

    conn = sqlite3.connect("expense.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM expenses")

    expenses = cursor.fetchall()

    conn.close()

    return render_template("index.html", expenses=expenses)

app.run(debug=True)



from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Expense Tracker is running!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)