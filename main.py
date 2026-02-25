from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import csv
import os

app = Flask(__name__)

DATABASE = "database/student.db"

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    message = ""
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        phone = request.form["phone"]
        password = request.form["password"]

        try:
            conn = sqlite3.connect(DATABASE)
            cursor = conn.cursor()

            cursor.execute(
                "INSERT INTO student (name, email, phone, password) VALUES (?, ?, ?, ?)",
                (name, email, phone, password)
            )

            conn.commit()
            conn.close()

            export_to_csv()

            return render_template("welcome.html", name=name)

        except sqlite3.IntegrityError:
            message = "⚠ Email already registered!"

    return render_template("register.html", message=message)

@app.route("/welcome/<username>")
def welcome(username):
    return render_template("welcome.html", name=username)

def export_to_csv():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute("SELECT name, email, phone, password FROM student")
    data = cursor.fetchall()
    conn.close()

    with open("database/student_data.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Email", "Phone", "Password"])
        writer.writerows(data)

if __name__ == "__main__":
    app.run(debug=True)