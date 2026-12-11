# froshims app
from cs50 import SQL
from flask import Flask, render_template, request

db = SQL("sqlite:///froshims.db")  # Connect to the SQLite database named froshims.db
app = Flask(__name__)
SPORTS = [
    "Soccer",
    "Basketball",
    "Volleyball",
    "Nut & ball",
]  # List of valid sports for registration
REGISTRANTS: dict[str, str] = (
    {}
)  # Dictionary to store registered users. This dictionary resets every time the server restarts, so it won't persist data between server restarts. In a real application, you would typically use a database to store this information persistently.


@app.route("/")
def index():
    return render_template("index.html", sports=SPORTS)


@app.route("/register", methods=["POST"])
def register():
    messages = []
    if not request.form.get(
        "name"
    ):  # request.form.getlist("name") if you want to get a list of values for the same field name (e.g., checkboxes). This is useful when you have multiple form fields with the same name and want to retrieve all selected values as a list.
        messages.append("Name is required.")
    if not request.form.get("sport") or request.form.get("sport") not in SPORTS:
        messages.append("Please select a valid sport.")
    if messages:
        return render_template("error.html", message=messages)
    name = request.form.get("name")
    sport = request.form.get("sport")
    # Store the registrant's name and sport in the REGISTRANTS dictionary
    REGISTRANTS[name] = sport

    # Also insert them in the db
    db.execute("INSERT INTO registrants (name, sport) VALUES (?, ?)", name, sport)
    return render_template(
        "registered.html", name=name, sport=sport, registrants=REGISTRANTS, db=db
    )
    # I could return redirect("/any_page") to redirect the user to another page after successful registration, but in this case, I am rendering the registered.html template directly with the registrant's name and sport.


@app.route("/delete", methods=["POST"])
def delete():
    registrant_id = request.form.get("id")
    if registrant_id:
        db.execute("DELETE FROM registrants WHERE id = ?", registrant_id)
    return render_template("registered.html", registrants=REGISTRANTS, db=db)
