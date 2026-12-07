from flask import Flask, render_template, request

app = Flask(__name__)

adminUser = ["adminUsername", "adminPassword"]
# Admin username and password
teacherUser = ["teacherUsername", "teacherPassword"]
studentUser = ["studentUsername", "studentPassword"]
@app.route("/")
@app.route("/", methods = ['Post', 'Get'])
def home():
    if request.method == 'POST':
        userInfo= [request.form['username'], request.form['password']]
        if userInfo[0] == adminUser[0] and userInfo[1] == adminUser[1]:
            return render_template("admin.html", data = adminUser)
        elif userInfo[0] == teacherUser[0] and userInfo[1]== teacherUser[1]:
            return render_template("teacher.html", data = teacherUser)
        elif userInfo[0] == studentUser[0] and userInfo[1] == studentUser[1]:
            return render_template("student.html", data = studentUser)
    return render_template("login.html", page_title="Login")

@app.route("/admin/", methods = ["Post"])
def admin():
    userInfo= [request.form['username'], request.form['password']]
    if userInfo[0] == adminUser[0] and userInfo[1] == adminUser[1]:
        return render_template("admin.html", data = adminUser)

@app.route("/logout/", methods = ["Post"])
def logout():
    return render_template("login.html")

if __name__ == "__main__":
    app.run(debug=True) 