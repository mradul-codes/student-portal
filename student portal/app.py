from flask import Flask, render_template, request, jsonify
import mysql.connector

app = Flask(__name__)

# MySQL Database Connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Mradulgoyal@#212008",
    database="adm"
)
cursor = db.cursor(dictionary=True)

@app.route("/")
def home():
    return render_template("full_style.html")

@app.route("/login", methods=["POST"])
def login():
    email = request.form.get("email")
    password = request.form.get("password")
    cursor.execute("SELECT * FROM students WHERE email=%s AND password=%s", (email, password))
    user = cursor.fetchone()
    if user:
        return jsonify({"status": "success", "user": user})
    else:
        return jsonify({"status": "fail", "message": "Invalid Email or Password"})

@app.route("/mark_attendance", methods=["POST"])
def mark_attendance():
    student_id = request.json.get("student_id")
    cursor.execute("INSERT INTO attendance (student_id, status) VALUES (%s, %s)", (student_id, "Present"))
    db.commit()
    return jsonify({"status": "success"})

@app.route("/get_schedule")
def get_schedule():
    cursor.execute("SELECT * FROM schedule")
    return jsonify(cursor.fetchall())



@app.route("/get_results/<int:student_id>")
def get_results(student_id):
    cursor.execute("SELECT * FROM results WHERE student_id=%s", (student_id,))
    return jsonify(cursor.fetchall())

@app.route("/get_attendance/<int:student_id>")
def get_attendance(student_id):
    cursor.execute("SELECT * FROM attendance WHERE student_id=%s ORDER BY date DESC", (student_id,))
    return jsonify(cursor.fetchall())

if __name__ == "__main__":
    app.run(debug=True)
