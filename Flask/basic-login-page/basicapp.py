from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    return " Hello User !!!! This is Manav's First Flask Creation "
@app.route("/about")
def about() :
    return "THis is the about section "
@app.route("/hero")
def hero() :
    return "This is hero section"
@app.route("/submit", methods =["GET", "POST"])
def submit() :
    if request.method == "POST":
        return "Your sent data"
    else :
        return "You are just viewing"
    