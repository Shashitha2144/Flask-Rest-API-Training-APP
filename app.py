# 1. Import the Flask class
from flask import Flask

# 2. Create an instance of the Flask class
# __name__ is a special Python variable that gets the name of the current module.
app = Flask(__name__)

# 3. Define a route using the @app.route() decorator
# This tells Flask that the home_page() function should be called
# when a user visits the root URL ('/').
@app.route('/')
def home_page():
    return "<h1>Hello, World!</h1><p>Welcome to your first Flask app.</p>"

# 4. Define another route with a dynamic part
# <username> is a variable. Whatever is typed in the URL in its place
# will be passed as an argument to the profile() function.
@app.route('/user/<username>')
def profile(username):
    # We use an f-string to embed the variable in the response.
    return f"<h1>Hello, {username}!</h1>"