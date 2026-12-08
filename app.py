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
def student():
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
            stu_id=request.form['tvsc_id']
            sem=request.form['tvsc_sem']
            connector = get_db_conn()
            cursor = connector.cursor(dictionary=True)
            data_=fetch_procedure_results(cursor,'takes_view_student_classes',[stu_id, sem])
            return render_template('student_display.html', data=data_)
        if "section_read" in request.form:
            course_id=request.form['sr_course_id']
            connector = get_db_conn()
            cursor = connector.cursor(dictionary=True)
            data_=fetch_procedure_results(cursor,'section_read',[course_id])
            return render_template('student_display.html', data=data_)
        if "advisor_read_student" in request.form:
            stu_id=request.form['ars_stu_id']
            connector = get_db_conn()
            cursor = connector.cursor(dictionary=True)
            data_=fetch_procedure_results(cursor,'advisor_read_student',[stu_id])
            return render_template('student_display.html', data=data_)
        if "student_update" in request.form:
            stu_id=request.form['su_stu_id']
            name_first=request.form['su_name_first']
            name_last=request.form['su_name_last']
            dept=request.form['su_dept_name']
            credits=request.form['su_tot_cred']
            connector = get_db_conn()
            cursor = connector.cursor(dictionary=True)
            fetch_procedure_results(cursor,'student_update',[stu_id, name_first, name_last, dept, credits])
            return render_template('student.html', data=studentUser)

@app.route('/teacher/', methods =['Post', 'Get'])
def teacher():
    if request.method == 'GET':
        return render_template('teacher.html', data = teacherUser)
    if request.method == 'POST':
        if "submitGrade" in request.form:
            studentID_ = request.form['submitGrade_studentID']
            courseID_ = request.form['submitGrade_courseID']
            secID_ = request.form['submitGrade_secID']
            semester_ = request.form['submitGrade_semester']
            year_ = request.form['submitGrade_year']
            newGrade_ = request.form['submitGrade_newGrade']
            connector = get_db_conn()
            cursor = connector.cursor(dictionary=True)
            data_ = fetch_procedure_results(cursor, 'takes_update_grade', [studentID_, courseID_, secID_, semester_, year_, newGrade_])
            return render_template('teacher.html', data= teacherUser)
        elif "addAdvisor" in request.form:
            studentID_ = request.form['addAdvisor_studentID']
            advisorID_ = request.form['addAdvisor_instructorID']
            connector = get_db_conn()
            cursor = connector.cursor(dictionary=True)
            data_ = fetch_procedure_results(cursor, 'advisor_create', [studentID_, advisorID_])
            return render_template('teacher.html', data= teacherUser)
        elif "modifyPrereq" in request.form:
            courseID_ = request.form['modifyPrereq_courseID']
            prereqID_ = request.form['modifyPrereq_prereqID']
            connector = get_db_conn()
            cursor = connector.cursor(dictionary=True)
            data_ = fetch_procedure_results(cursor, 'prereq_create', [courseID_, prereqID_])
            return render_template('teacher.html', data= teacherUser)
        elif "removeStudent" in request.form:
            studentID_ = request.form['removeStudent_studentID']
            courseID_ = request.form['removeStudent_courseID']
            secID_ = request.form['removeStudent_secID']
            semester_ = request.form['removeStudent_semester']
            year_ = request.form['removeStudent_year']
            newGrade_ = request.form['removeStudent_newGrade']
            connector = get_db_conn()
            cursor = connector.cursor(dictionary=True)
            data_ = fetch_procedure_results(cursor, 'takes_drop', [studentID_, courseID_, secID_, semester_, year_, newGrade_])
            return render_template('teacher.html', data= teacherUser)
        elif "checkRoster" in request.form:
            courseID_ = request.form['checkRoster_courseID']
            connector = get_db_conn()
            cursor = connector.cursor(dictionary=True)
            data_ = fetch_procedure_results(cursor, 'takes_one_class', [courseID_])
            return render_template('teacherCourseRoster.html', data= data_)
        elif "checkSection" in request.form:
            semester_ = request.form['checkSection_semester']
            connector = get_db_conn()
            cursor = connector.cursor(dictionary=True)
            data_ = fetch_procedure_results(cursor, 'section_by_semester', [semester_])
            return render_template('teacherCourseRoster.html', data= data_)
        elif "modifyPersonalInfo" in request.form:
            id_ = request.form['modifyPersonalInfo_ID']
            name_ = request.form['modifyPersonalInfo_name']
            dept_ = request.form['modifyPersonalInfo_dept']
            salary_ = request.form['modifyPersonalInfo_salary']
            cursor = connector.cursor(dictionary=True)
            data_ = fetch_procedure_results(cursor, 'instructor_update', [id_, name_, dept_, salary_])
            return render_template('teacher.html', data= teacherUser)
        else:
            return render_template('teacher.html', data= teacherUser)


if __name__ == "__main__":
    app.run(debug=True) 