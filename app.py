from flask import Flask, render_template, request

app = Flask(__name__)

adminUser = ["adminUsername", "adminPassword"]
# Admin username and password
teacherUser = ["teacherUsername", "teacherPassword"]
studentUser = ["studentUsername", "studentPassword"]
@app.route("/")
def home():
    return render_template("login.html", page_title="Login")


if __name__ == "__main__":
    app.run(debug=True) 