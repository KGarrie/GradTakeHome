from flask import Flask, render_template, request, redirect, session, url_for, flash
import mysql.connector

app = Flask(__name__)
app.secret_key = "supersecretkey"

def get_db():
    return mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="Ninarinototin007",
        database="flask_app"
    )

def create_users_table():
    print("creating user tables")
    conn = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="Ninarinototin007"
    )


    cursor = conn.cursor()

    cursor.execute("CREATE DATABASE IF NOT EXISTS flask_app")

    cursor.close()
    conn.close()

    conn = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="password",
        database="flask_app"
    )

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(100) NOT NULL,
            email VARCHAR(150) NOT NULL UNIQUE,
            password VARCHAR(255) NOT NULL
        )
    """)

    conn.commit()
    cursor.close()
    conn.close()

@app.route("/")
def start():
    return redirect(url_for("login"))

@app.route("/register", methods = ["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("INSERT INTO users (username, email, password) VALUES (%s, %s, %s)", (username, email, password))

        conn.commit()
        cursor.close()
        conn.close()

        return redirect(url_for("login"))
    return render_template("register.html")

@app.route("/home")
def home():
    if "user_id" not in session:
        return redirect(url_for("login"))
    return "you have logged in successfully"

@app.route("/login", methods = ["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("SELECT id FROM users WHERE email = %s AND password = %s", (email, password))

        user = cursor.fetchone()

        cursor.close()
        conn.close()

        if user:
            session["user_id"] = user[0]
            return redirect(url_for("home"))
        
        flash("your username or password is incorrect")
        return redirect(url_for("login"))
 
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    create_users_table()
    app.run(host = "127.0.0.1", port = 5000, debug = True, use_reloader = False)