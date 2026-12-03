from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return " Hello User !!!! This is Manav's First Flask Creation "
