from flask import Flask, render_template, request
import json, mysql.connector
from pathlib import Path


app = Flask(__name__)

config_path = Path(__file__).resolve().parent / 'config.json'
with open(config_path) as f:
    config = json.load(f)


# Need to import procedures before this will work
# Also configure config.json

adminUser = ["adminUsername", "adminPassword"]
# Admin username and password
teacherUser = ["teacherUsername", "teacherPassword"]
studentUser = ["studentUsername", "studentPassword"]


IS_ADMIN = False
IS_PROFESSOR = False


def fetch_procedure_results(cursor, proc_name, args=()):
    cursor.callproc(proc_name, args)
    for result in cursor.stored_results():
        columns = result.column_names
        return [dict(zip(columns, row)) for row in result.fetchall()]
    return []

def get_db_conn():
    return mysql.connector.connect(
        host=config['host'],
        database=config['dbname'],
        user=config['user'],
        password=config['pass']
    )



@app.route("/")
@app.route("/", methods = ['Post', 'Get'])
def home():
    if request.method == 'POST':
        userInfo= [request.form['username'], request.form['password']]
        if userInfo[0] == adminUser[0] and userInfo[1] == adminUser[1]:
            IS_ADMIN = True
            IS_PROFESSOR = True
            return render_template("admin.html", data = adminUser)
        elif userInfo[0] == teacherUser[0] and userInfo[1]== teacherUser[1]:
            IS_PROFESSOR = True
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


# Can be used to browse data , can add features for modifying data
@app.route("/browse/", methods = ["Get", "Post"])
def browse(headers = None, data = None):
    CAN_EDIT = IS_ADMIN or IS_PROFESSOR
    CAN_DELETE = IS_ADMIN 

    if headers is None or data is None:
        print("Headers / data missing!", headers, data)
        return 67
    
    
    if request.method == "POST":
        if not CAN_EDIT:
            return 404

        
    
    # data = [
    #     { "ID": 67, "Name": "Bjork", "Credits":32, "GPA": 3.2},
    #     {"ID": 99, "Name": "Brendan", "Credits": 2, "GPA": 4.0}
    # ]
    
    # headers = data[0].keys() if data else []
    
    
    # print(data, headers)]]]
    return render_template("browse.html", headers = headers, data = data)


# Brendan: Placeholder to test /browse

# @app.route('/teacher/', methods = ['Get'])
# def teacher():
#     if not (IS_PROFESSOR or IS_ADMIN):
#         return 404    

#     cursor = get_db_conn()
#     data = fetch_procedure_results(cursor, 'teaches_read')
#     headers = data[0].keys() if data else []
#     return browse(headers, data)

#Student's page procedures

@app.route('/student/', methods = ['Post','Get'])
def takes_enroll():
    if request.method == 'POST':
        if "takes_enroll" in request.form:
            stu_id=request.form['te_stu_id']
            course_id=request.form['te_course_id']
            sec_id=request.form['te_sec_id']
            sem=request.form['te_sem']
            year="2026"
            grade=None
            connector = get_db_conn()
            cursor = connector.cursor(dictionary=True)
            fetch_procedure_results(cursor,'takes_enroll',[stu_id, course_id, sec_id, sem, year,grade])
            return render_template('student.html', data=studentUser)
        if "takes_drop" in request.form:
            stu_id=request.form['td_stu_id']
            course_id=request.form['td_course_id']
            sec_id=request.form['td_sec_id']
            sem=request.form['td_sem']
            year=request.form['td_year']
            grade=None
            connector = get_db_conn()
            cursor = connector.cursor(dictionary=True)
            fetch_procedure_results(cursor,'takes_drop',[stu_id, course_id, sec_id, sem, year,grade])
            return render_template('student.html', data=studentUser)
        if "takes_view_student_classes" in request.form:
            stu_id=request.form['tvsc_stu_id']
            sem=request.form['tvsc_sem']
            connector = get_db_conn()
            cursor = connector.cursor(dictionary=True)
            data_=fetch_procedure_results(cursor,'takes_view_student_classes',[stu_id, sem])
            return render_template('student_display.html', data=data_)


if __name__ == "__main__":
    app.run(debug=True) 