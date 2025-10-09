Lab 6 – Flask & Django Web Frameworks

This repo has two small web apps I built for the lab. One uses Flask (lightweight) and the other uses Django (full-featured). The goal is to show basic routing, templates, a simple form in Flask, and a model + admin in Django.

How to run the Flask app
cd flask_app
python -m venv .venv
# Windows: .\.venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate

pip install -r requirements.txt
python app.py

Open http://127.0.0.1:5000

/ → “Welcome to Flask!”

/hello/YourName → greeting rendered by a Jinja2 template

/form → enter a name, submits to /greet and shows a personalized message


How to run the Django app
cd django_project
python -m venv .venv
# Windows: .\.venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver

Open http://127.0.0.1:8000

/ → “Hello from Django!”

/greet/YourName/ → templated greeting

/admin/ → log in and add Message rows

/messages/ → shows all saved messages

What I built

Flask

Home route / with a plain HTML message

Dynamic route /hello/<name> using a Jinja2 template

A simple form at /form that posts to /greet and displays a personalized greeting
(templates: base.html, hello.html, form.html)

Django

Project + app with a homepage /

Dynamic greeting at /greet/<name>/ using the Django template engine

Message model with a text field, registered in the admin

View at /messages/ that lists all Message objects
