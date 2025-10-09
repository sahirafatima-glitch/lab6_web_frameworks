from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    # Requirement: A home route that returns an HTML message
    return "<h1>Welcome to Flask!</h1>"

@app.route("/hello/<name>")
def hello_name(name):
    # Requirement: A dynamic route using a Jinja2 template
    return render_template("hello.html", name=name)

@app.route("/form", methods=["GET"])
def name_form():
    # Show a simple form that asks for a name
    return render_template("form.html")

@app.route("/greet", methods=["POST"])
def greet():
    # On submission, display a personalized greeting on a new route
    name = request.form.get("name", "World")
    # Render with the same hello template to avoid duplication
    return render_template("hello.html", name=name)

if __name__ == "__main__":
    app.run(debug=True)
