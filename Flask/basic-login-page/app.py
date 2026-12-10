from flask import Flask, Response, request, redirect, url_for, session
app = Flask(__name__)
app.secret_key = "secret"

@app.route("/", methods = ["GET", "POST"])
def login () :
    if request.method == "POST" :
        username = request.form["username"]
        password = request.form["password"]
        
        if username == "admin" and password == "123" :
            # To store in session
            session["user"] = username
            return redirect(url_for("welcome"))
        else :
            #mimetype is used to specify data in this case we used it so that the complete htm page doesn't loads, it only shows the text
            return Response("Invalid Credentials. Try Again ", mimetype = "text/plain")
    return '''
    <form method="post">
        <label for="username">Username:</label>
        <input type="text" id="username" name="username"><br><br>
        <label for="password">Password:</label>
        <input type="password" id="password" name="password"><br><br>
        <input type="submit" value="Login">
    </form>
'''
@app.route("/welcome")
def welcome():
    if "user" in session :
        return f'''
        <h1>Welcome {session["user"]} </h1>
        <a href = "/logout">Logout</a>
        '''
    else :
        return redirect(url_for("login"))

@app.route("/logout")
def logoutr():
    session.pop("user", None)
    return redirect(url_for("login"))
