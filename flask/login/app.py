from cs50 import SQL
from flask import Flask, redirect, render_template, request, session
from flask_session import Session

db = SQL("sqlite:///users.db")  # Configure app
app = Flask(__name__)

# Configure session
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)


@app.route("/")
def index():
    return render_template("index.html", name=session.get("username"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if session.get(
        "username"
    ):  # This is to prevent users from logging in again if they are already logged in
        return redirect("/")
    if request.method == "POST":
        username = (
            request.form.get("username")
            if request.form.get(
                "username"
            )  # store the form's username value in the local variable "username"
            else "Anonymous"
        )

        password = (
            request.form.get("password")
            if request.form.get(
                "password"
            )  # store the form's password value in the local variable "password"
            else "No Password"
        )

        if (
            username in [user["username"] for user in db.execute("SELECT * FROM users")]
            and password
            == db.execute("SELECT password FROM users WHERE username = ?", username)[0][
                "password"
            ]
        ):
            session["username"] = (
                username  # Now that the user is authenticated, we store their username (NOT password) in the session to keep them logged in
            )
            return redirect("/")
        else:
            return render_template(
                "login.html", error="Username and password not match"
            )
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")
