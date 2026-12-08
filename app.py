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
    global IS_ADMIN, IS_PROFESSOR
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
def browse(headers = None, data = None, tbl_name = None):
    global IS_ADMIN, IS_PROFESSOR
    
    CAN_EDIT = IS_ADMIN or IS_PROFESSOR
    CAN_DELETE = IS_ADMIN 

    if headers is None or data is None:
        print("Headers / data missing!", headers, data)
        return
    
    
    if request.method == "POST":
        if not CAN_EDIT:
            return
    
    print(f"Can edit:{CAN_EDIT}, can delete: {CAN_DELETE}")
    
    # print(data, headers)]]]
    return render_template("browse.html", headers = headers, data = data, table_name = tbl_name)


@app.route("/admin_home/", methods = ['POST', 'GET'])
def admin_home():
    
    formData = None
    action = None
    
    if request.method == "GET":
        action = request.args.get('action')
        formData = request.args

    elif request.method == "POST":
        action = request.form.get('action')
        formData = request.form

    if not action:
        print("No action found, defaulting!")
        return render_template('admin.html', data=adminUser)
    

    print(action)

    connection = get_db_conn()
    cursor = connection.cursor(dictionary=True)
    showBrowser = False
    
    def safeLookup(item):
        if item not in formData:
            print("MISSING KEY : " + item + " in: " + action)
            return None
        var = formData.get(item)
        return var
    
    match action:
        case "modifyPersonalInfo":
                    id_ = request.form['modifyPersonalInfo_ID']
                    fname_ = request.form['modifyPersonalInfo_fname']
                    lname_ = request.form['modifyPersonalInfo_lname']
                    dept_ = request.form['modifyPersonalInfo_dept']
                    salary_ = request.form['modifyPersonalInfo_salary']
                    data_ = fetch_procedure_results(cursor, 'instructor_update', [id_, fname_, lname_, dept_, salary_])
        case "addCourse":
            data_ = fetch_procedure_results(cursor, 'course_create', [
                safeLookup("course_ID"),
                safeLookup("title"),
                safeLookup("dept_name"),
                safeLookup('credits')
            ])

        case "viewCourse":
            data_ = fetch_procedure_results(cursor, 'course_read', [])#, [safeLookup('course_ID')])
            showBrowser = True

        case "updateCourse":
            data_ = fetch_procedure_results(cursor, 'course_update', [
                safeLookup('course_ID'),
                 safeLookup('title'),
                safeLookup('dept_name'),
                    safeLookup('credits')
                ])

        case "deleteCourse":
            data_ = fetch_procedure_results(cursor, 'course_delete', [
                safeLookup('course_ID')
            ])

        case "addSection":
            data_ = fetch_procedure_results(cursor, 'section_create', [
                safeLookup('course_ID'),
                safeLookup('sec_ID'),
                safeLookup('semester'),
                 safeLookup('year'),
                safeLookup('building'),
                safeLookup('room_num'),
                safeLookup('time_slot_ID')
            ])

        case "viewSection":
            data_ = fetch_procedure_results(cursor, 'section_read', [
                safeLookup('course_ID')
                # safeLookup('sec_ID'),
                # safeLookup('semester'),
                # safeLookup('year')
            ])
            showBrowser = True


        case "updateSection":
            data_ = fetch_procedure_results(cursor, 'section_update', [
                safeLookup('course_ID'),
                safeLookup('sec_ID'),
                safeLookup('semester'),
                safeLookup('year'),
                safeLookup('building'),
                safeLookup('room_num'),
                safeLookup('time_slot_ID')
            ])
            
        case "deleteSection":
            data_ = fetch_procedure_results(cursor, 'section_delete', [
                safeLookup('course_ID'),
                safeLookup('sec_ID'),
                safeLookup('semester'),
                safeLookup('year')
            ])

        case "addDepartment":
            data_ = fetch_procedure_results(cursor, 'department_create', [
                safeLookup('dept_name'),
                safeLookup('building'),
                safeLookup('budget')
            ])

        case "viewDepartment":
            data_ = fetch_procedure_results(cursor, 'department_read', [safeLookup('dept_name')])
            showBrowser = True

        case "updateDepartment":
            data_ = fetch_procedure_results(cursor, 'department_update', [
                safeLookup('old_dept_name'),
                safeLookup('dept_name'),
                safeLookup('building'),
                safeLookup('budget')
            ])

        case "deleteDepartment":
            data_ = fetch_procedure_results(cursor, 'department_drop', [
                safeLookup('dept_name')
            ])

        case "addInstructor":
            data_ = fetch_procedure_results(cursor, 'instructor_create', [
                safeLookup('ID'),
                safeLookup('name_first'),
                safeLookup('name_last'),
                safeLookup('dept_name'),
                safeLookup('salary')
            ])

        case "viewInstructor":
            data_ = fetch_procedure_results(cursor, 'instructor_read', [safeLookup('ID')])
            showBrowser = True


        case "updateInstructor":
            data_ = fetch_procedure_results(cursor, 'instructor_update', [
                safeLookup('ID'),
                safeLookup('name_first'),
                safeLookup('name_last'),
                safeLookup('dept_name'),
                safeLookup('salary')
            ])

        case "deleteInstructor":
            data_ = fetch_procedure_results(cursor, 'instructor_drop', [
                safeLookup('ID')
            ])

            # STUDENT
        case "addStudent":
            data_ = fetch_procedure_results(cursor, 'student_create', [
                safeLookup('ID'),
                safeLookup('name_first'),
                safeLookup('name_last'),
                safeLookup('dept_name'),
                 safeLookup('tot_cred')
            ])

        case "viewStudent":
            data_ = fetch_procedure_results(cursor, 'student_read', [safeLookup('ID')])
            showBrowser = True


        case "updateStudent":
            data_ = fetch_procedure_results(cursor, 'student_update', [
                safeLookup('ID'),
               safeLookup('name_first'),
                safeLookup('name_last'),
                safeLookup('dept_name'),
                safeLookup('tot_cred')
            ])

        case "deleteStudent":
           data_ = fetch_procedure_results(cursor, 'student_drop', [
                safeLookup('ID')
            ])

        case "addPrereq":
                data_ = fetch_procedure_results(cursor, 'prereq_create', [
                    safeLookup('course_ID'),
                    safeLookup('prereq_ID')
                ])

        case "viewPrereq":
                data_ = fetch_procedure_results(cursor, 'prereq_read', [safeLookup('course_ID')])
                showBrowser = True


        case "updatePrereq":
                data_ = fetch_procedure_results(cursor, 'prereq_update', [
                    safeLookup('course_ID'),
                    safeLookup('new_prereq_ID')
                ])

        case "deletePrereq":
                data_ = fetch_procedure_results(cursor, 'prereq_drop', [
                    safeLookup('course_ID'),
                    safeLookup('prereq_ID')
                ])

        case "addTakes":
                data_ = fetch_procedure_results(cursor, 'takes_enroll', [
                    safeLookup('student_ID'),
                    safeLookup('course_ID'),
                    safeLookup('sec_ID'),
                    safeLookup('semester'),
                    safeLookup('year'),
                    safeLookup('grade')
                ])

        case "viewTakes":
                data_ = fetch_procedure_results(cursor, 'takes_view_student_classes', [safeLookup('student_ID'), safeLookup('semester')])
                showBrowser = True


        case "updateTakes":
                data_ = fetch_procedure_results(cursor, 'takes_update', [
                    safeLookup('student_ID'),
                    safeLookup('old_course_ID'),
                    safeLookup('new_course_ID'),
                    safeLookup('sec_ID'),
                    safeLookup('semester'),
                    safeLookup('year'),
                    safeLookup('grade')
                ])

        case "deleteTakes":
                data_ = fetch_procedure_results(cursor, 'takes_drop', [
                    safeLookup('student_ID'),
                    safeLookup('course_ID'),
                    safeLookup('sec_ID'),
                    safeLookup('semester'),
                    safeLookup('year')
                ])

        case "addTeaches":
                data_ = fetch_procedure_results(cursor, 'teaches_create', [
                    safeLookup('instructor_ID'),
                    safeLookup('course_ID'),
                    safeLookup('sec_ID'),
                    safeLookup('semester'),
                    safeLookup('year')
                ])

        case "viewTeaches":
                data_ = fetch_procedure_results(cursor, 'teaches_read', [])
                showBrowser = True


        case "updateTeaches":
                data_ = fetch_procedure_results(cursor, 'teaches_update', [
                    safeLookup('instructor_ID'),
                    safeLookup('course_ID'),
                    safeLookup('sec_ID'),
                    safeLookup('semester'),
                    safeLookup('year'),
                    safeLookup('new_course_ID')
                ])

        case "deleteTeaches":
                data_ = fetch_procedure_results(cursor, 'teaches_drop', [
                    safeLookup('instructor_ID'),
                    safeLookup('course_ID'),
                    safeLookup('sec_ID'),
                    safeLookup('semester'),
                    safeLookup('year')
                ])

        case "addTimeSlot":
                data_ = fetch_procedure_results(cursor, 'time_slot_create', [
                    safeLookup('time_slot_ID'),
                    safeLookup('day'),
                    safeLookup('start_hr'),
                    safeLookup('start_min'),
                    safeLookup('end_hr'),
                    safeLookup('end_min')
                ])

        case "viewTimeSlot":
                data_ = fetch_procedure_results(cursor, 'time_slot_read', [
                    safeLookup('time_slot_ID'),
                    safeLookup('day'),
                    safeLookup('start_hr'),
                    safeLookup('start_min')])
                
                showBrowser = True


        case "updateTimeSlot":
                data_ = fetch_procedure_results(cursor, 'time_slot_update', [
                    safeLookup('time_slot_ID'),
                    safeLookup('day'),
                    safeLookup('start_hr'),
                    safeLookup('start_min'),
                    safeLookup('end_hr'),
                    safeLookup('end_min')
                ])

        case "deleteTimeSlot":
                data_ = fetch_procedure_results(cursor, 'time_slot_drop', [
                    safeLookup('time_slot_ID'),
                    safeLookup('day'),
                    safeLookup('start_hr'),
                    safeLookup('start_min')
                ])

        case _:
                data_ = []

    connection.commit()
    cursor.close()
    connection.close()
    
    print(action, data_)
    
    headers = list(data_[0].keys()) if data_ else []

    return render_template('admin.html', data=data_, headers=headers, showBrowser = showBrowser)            


@app.route('/student/', methods = ['POST','GET'])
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
            connector.commit()
            return render_template('student.html', data=studentUser)
        if "takes_drop" in request.form:
            stu_id=request.form['td_stu_id']
            course_id=request.form['td_course_id']
            sec_id=request.form['td_sec_id']
            sem=request.form['td_sem']
            year=request.form['td_year']
            # grade=None
            connector = get_db_conn()
            cursor = connector.cursor(dictionary=True)
            fetch_procedure_results(cursor,'takes_drop',[stu_id, course_id, sec_id, sem, year])
            connector.commit()

            return render_template('student.html', data=studentUser)
        if "takes_view_student_classes" in request.form:
            stu_id=request.form['tvsc_stu_id']
            sem=request.form['tvsc_sem']
            connector = get_db_conn()
            cursor = connector.cursor(dictionary=True)
            data_=fetch_procedure_results(cursor,'takes_view_student_classes',[stu_id, sem])
            connector.commit()
            return render_template('student_display.html', data=data_)
        if "section_read" in request.form:
            course_id=request.form['sr_course_id']
            connector = get_db_conn()
            cursor = connector.cursor(dictionary=True)
            data_=fetch_procedure_results(cursor,'section_read',[course_id])
            connector.commit()
            return render_template('student_display.html', data=data_)
        if "advisor_read_student" in request.form:
            stu_id=request.form['ars_stu_id']
            connector = get_db_conn()
            cursor = connector.cursor(dictionary=True)
            data_=fetch_procedure_results(cursor,'advisor_read_student',[stu_id])
            connector.commit()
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
            connector.commit()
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
            connector.commit()
            return render_template('teacher.html', data= teacherUser)
        elif "addAdvisor" in request.form:
            studentID_ = request.form['addAdvisor_studentID']
            advisorID_ = request.form['addAdvisor_instructorID']
            connector = get_db_conn()
            cursor = connector.cursor(dictionary=True)
            data_ = fetch_procedure_results(cursor, 'advisor_create', [studentID_, advisorID_])
            connector.commit()
            return render_template('teacher.html', data= teacherUser)
        elif "modifyPrereq" in request.form:
            courseID_ = request.form['modifyPrereq_courseID']
            prereqID_ = request.form['modifyPrereq_prereqID']
            connector = get_db_conn()
            cursor = connector.cursor(dictionary=True)
            data_ = fetch_procedure_results(cursor, 'prereq_create', [courseID_, prereqID_])
            connector.commit()
            return render_template('teacher.html', data= teacherUser)
        elif "removeStudent" in request.form:
            studentID_ = request.form['removeStudent_studentID']
            courseID_ = request.form['removeStudent_courseID']
            secID_ = request.form['removeStudent_secID']
            semester_ = request.form['removeStudent_semester']
            year_ = request.form['removeStudent_year']
            # newGrade_ = request.form['removeStudent_newGrade']
            connector = get_db_conn()
            cursor = connector.cursor(dictionary=True)
            data_ = fetch_procedure_results(cursor, 'takes_drop', [studentID_, courseID_, secID_, semester_, year_])
            connector.commit()
            return render_template('teacher.html', data= teacherUser)
        elif "checkRoster" in request.form:
            courseID_ = request.form['checkRoster_courseID']
            connector = get_db_conn()
            cursor = connector.cursor(dictionary=True)
            data_ = fetch_procedure_results(cursor, 'takes_one_class', [courseID_])
            connector.commit()
            return render_template('teacherCourseRoster.html', data= data_)
        elif "checkSection" in request.form:
            semester_ = request.form['checkSection_semester']
            connector = get_db_conn()
            cursor = connector.cursor(dictionary=True)
            data_ = fetch_procedure_results(cursor, 'section_by_semester', [semester_])
            connector.commit()
            return render_template('teacherCourseRoster.html', data= data_)
        elif "modifyPersonalInfo" in request.form:
            id_ = request.form['modifyPersonalInfo_ID']
            fname_ = request.form['modifyPersonalInfo_fname']
            lname_ = request.form['modifyPersonalInfo_lname']
            dept_ = request.form['modifyPersonalInfo_dept']
            salary_ = request.form['modifyPersonalInfo_salary']
            
            conn = get_db_conn()
            cursor = conn.cursor(dictionary=True)
            data_ = fetch_procedure_results(cursor, 'instructor_update', [id_, fname_, lname_, dept_, salary_])
            conn.commit()
            cursor.close()
            conn.close()
            return render_template('teacher.html', data= teacherUser)
        else:
            return render_template('teacher.html', data= teacherUser)


if __name__ == "__main__":
    app.run(debug=True) 