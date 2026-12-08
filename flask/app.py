# Test file
from flask import Flask, render_template, request

# render_template is a function provided by Flask that allows you to render HTML templates. It takes the name of the template file as an argument and returns the rendered HTML content. This function is commonly used to separate the presentation logic (HTML) from the application logic (Python code) in Flask applications.
app = Flask(__name__)


@app.route("/")
def index():
    return '<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>Flask Test</title></head><body><h1>Hello, Flask!</h1></body></html>'


# OR
@app.route("/hello")
def hello():
    name = request.args.get(
        "name", "World"
    )  # This line retrieves the value of the "name" query parameter from the URL. If the parameter is not provided, it defaults to "World". For example, if the URL is /hello?name=John, the value of name will be "John". If the URL is /hello without any query parameters, name will be set to "World". ANother way to do this is by:
    # if "name" in request.args:
    #     name = request.args["name"]
    # else:
    #     name = "World"
    return render_template(
        "hello.html", placeholder=name
    )  # This will output the hello.html file, and the name variable will be passed to the template, allowing you to dynamically display the value of name in the rendered HTML. As per documentation, the render_template function looks for templates in the templates folder by default, so make sure to place your hello.html file inside a folder named templates in the same directory as your Flask application.


@app.route(
    "/signup", methods=["GET", "POST"]
)  # support both GET and POST methods for the signup route. When a user accesses the /signup URL with a GET request, the signup() function will be called, which will render the signup.html template. When the form in signup.html is submitted, it will send a POST request to the same /signup URL, and you can handle the form submission logic in the same function. When handling POST requests, you can access the submitted form data using request.form, which is a dictionary-like object that contains the form data sent in the request. You can retrieve specific form fields by their names, for example, request.form["name"] to get the value of the "name" field from the submitted form.
def signup():
    return render_template(
        "signup.html"
    )  # This will output the signup.html file, which is a form that allows users to enter their email address. The form will submit the data to the /submit route using the POST method.


@app.route("/success", methods=["POST", "GET"])
def success():
    if request.method == "GET":
        return render_template(
            "success.html", method="GET"
        )  # This will output the success.html file, and the method variable will be passed to the template, allowing you to dynamically display the request method in the rendered HTML.
    elif request.method == "POST":
        email = request.form["email"]
        return render_template(
            "success.html", email=email, method="POST"
        )  # This will output the success.html file, and the email variable will be passed to the template, allowing you to dynamically display the submitted value in the rendered HTML.


@app.route("/requestmethods", methods=["GET", "POST"])
def request_methods():
    return render_template("requestmethods.html")
