DELIMITER //

DROP PROCEDURE IF EXISTS `advisor_create`//
CREATE PROCEDURE `advisor_create`(studentID varchar(5), instructorID varchar(5))
begin 
insert into advisor values (studentID, instructorID);  
END//

DROP PROCEDURE IF EXISTS `advisor_delete`//
CREATE PROCEDURE `advisor_delete`(student_ID varchar(5), instructor_ID varchar(5))
begin 
delete from advisor where s_ID = student_ID AND i_ID = instructor_ID;
END//

DROP PROCEDURE IF EXISTS `advisor_read`//
CREATE PROCEDURE `advisor_read`()
begin 
select * from advisor;  
END//

DROP PROCEDURE IF EXISTS `advisor_read_student`//
CREATE PROCEDURE `advisor_read_student`(student_ID varchar(5))
begin 
select * from advisor where advisor.s_id = student_ID;  
END//

DROP PROCEDURE IF EXISTS `advisor_update`//
CREATE PROCEDURE `advisor_update`(student_ID varchar(5), instructor_ID varchar(5))
BEGIN
update advisor set i_ID = instructor_ID where s_ID = student_ID;
END//

DROP PROCEDURE IF EXISTS `course_create`//
CREATE PROCEDURE `course_create`(course__ID varchar(8), title_ varchar(50), dept__name varchar(20), credits_ decimal(2,0))
BEGIN
insert into course values (course__ID, title_, dept__name, credits_);
END//

DROP PROCEDURE IF EXISTS `course_delete`//
CREATE PROCEDURE `course_delete`(course__ID varchar(8))
BEGIN
delete from course where course_ID = course__ID;
END//

DROP PROCEDURE IF EXISTS `course_read`//
CREATE PROCEDURE `course_read`()
BEGIN
select * from course;
END//

DROP PROCEDURE IF EXISTS `course_update`//
CREATE PROCEDURE `course_update`(course__ID varchar(8), title_ varchar(50), dept__name varchar(20), credits_ decimal(2,0))
BEGIN
update course set title = title_, dept_name = dept__name, credits = credits_ where course_ID = course__ID;
END//

DROP PROCEDURE IF EXISTS `department_create`//
CREATE PROCEDURE `department_create`(d_name varchar(20), build varchar(15), budg decimal(12,2))
BEGIN
    INSERT INTO department
    VALUES(d_name, build, budg) ;
END//

DROP PROCEDURE IF EXISTS `department_read`//
CREATE PROCEDURE `department_read`(d_name varchar(20))
BEGIN
    SELECT * FROM department  WHERE
    d_name = department.dept_name ;
END//

DROP PROCEDURE IF EXISTS `department_read_all`//
CREATE PROCEDURE `department_read_all`()
BEGIN
    SELECT * FROM department ;
END//

DROP PROCEDURE IF EXISTS `department_drop`//
CREATE PROCEDURE `department_drop`(d_name varchar(20))
BEGIN
    DELETE FROM department WHERE 
    d_name = department.dept_name  ;
END//

DROP PROCEDURE IF EXISTS `department_update`//
CREATE PROCEDURE `department_update`(original_name varchar(20), d_name varchar(20), build varchar(15), budg decimal(12,2))
BEGIN
    UPDATE department
    SET dept_name = d_name,
        building = build,
        budget = budg
    WHERE dept_name = original_name ;
END//

DROP PROCEDURE IF EXISTS `instructor_create`//
CREATE PROCEDURE `instructor_create`(i_ID varchar(5), fName varchar(20), lName varchar(20), deptName varchar(20), salary decimal(8,2))
BEGIN
    INSERT INTO instructor
    VALUES(i_ID , fName, lName, deptName, salary) ;
END//

DROP PROCEDURE IF EXISTS `instructor_read`//
CREATE PROCEDURE `instructor_read`(i_ID varchar(5))
BEGIN
    SELECT * FROM instructor WHERE
    i_ID = instructor.ID ;
END//

DROP PROCEDURE IF EXISTS `instructor_read_all`//
CREATE PROCEDURE `instructor_read_all`()
BEGIN
    SELECT * FROM instructor WHERE
    i_ID = instructor.ID ;
END//

DROP PROCEDURE IF EXISTS `instructor_drop`//
CREATE PROCEDURE `instructor_drop`(i_ID varchar(5), fName varchar(20), lName varchar(20), deptName varchar(20), salary decimal(8,2))
BEGIN
    DELETE FROM instructor WHERE 
    i_ID = instructor.ID AND fName = instructor.name_first AND lName = instructor.name_last AND deptName = instructor.dept_name AND salary = instructor.salary ;
END//

DROP PROCEDURE IF EXISTS `instructor_update`//
CREATE PROCEDURE `instructor_update`(id_ varchar(5), Fname_ varchar(20), Lname_ varchar(20), dept_ varchar(20), salary_ decimal(8,2))
BEGIN
  update instructor set name_first = Fname_, name_last = Lname_, dept_name = dept_, salary = salary_ where id = id_;
END//


DROP PROCEDURE IF EXISTS `prereq_create`//
CREATE PROCEDURE `prereq_create`(c_ID varchar(8), pre_ID varchar(8))
BEGIN
    INSERT INTO prereq
    VALUES(c_ID, pre_ID) ;
END//

DROP PROCEDURE IF EXISTS `prereq_read`//
CREATE PROCEDURE `prereq_read`(c_ID varchar(8))
BEGIN
    SELECT * FROM prereq  WHERE
    c_ID = prereq.course_ID ;
END//

DROP PROCEDURE IF EXISTS `prereq_update`//
CREATE PROCEDURE `prereq_update`(course_id_ varchar(8), prereq_id_ varchar(8))
BEGIN
  update prereq set prereq_id = prereq_id_ where course_id = course_id_;
END//


DROP PROCEDURE IF EXISTS `prereq_drop`//
CREATE PROCEDURE `prereq_drop`(course_id_ varchar(8), prereq_id_ varchar(8))
BEGIN
    DELETE FROM prereq
    WHERE course_ID = course_id_ AND prereq_ID = prereq_id_ ;
END//

DROP PROCEDURE IF EXISTS `time_slot_drop`//
CREATE PROCEDURE `time_slot_drop`(c_ID varchar(8), pre_ID varchar(8))
BEGIN
    DELETE FROM prereq WHERE 
     c_ID = prereq.course_ID AND pre_ID = prereq.prereq_ID ;
END//

DROP PROCEDURE IF EXISTS `section_create`//
CREATE PROCEDURE `section_create`(courseID varchar(8),secID varchar(8), section_semester varchar(6), section_year decimal(4,0), section_building varchar(15), section_room_num varchar(7), section_time_slot_ID varchar(4))
BEGIN
	INSERT INTO section
    VALUES(courseID, secID, section_semester, section_year, section_building, section_room_num, section_time_slot_ID);
END//

DROP PROCEDURE IF EXISTS `section_delete`//
CREATE PROCEDURE `section_delete`(courseID varchar(8),secID varchar(8), section_semester varchar(6), section_year decimal(4,0), section_building varchar(15), section_room_num varchar(7), section_time_slot_ID varchar(4))
BEGIN
    DELETE FROM section
    WHERE courseID=course_ID
    AND secID=sec_ID
    AND section_semester=semester
    AND section_year=year
    AND section_buiding=building
    AND section_room_num=room_num
    AND section_time_slot_ID=time_slot_ID;
END//

DROP PROCEDURE IF EXISTS `section_read_all`//
CREATE PROCEDURE `section_read_all`()
BEGIN 
	SELECT *
    FROM section;
END//

DROP PROCEDURE IF EXISTS `section_read`//
CREATE PROCEDURE `section_read`(courseID varchar(8))
BEGIN 
	SELECT * FROM section
    WHERE courseID = course_ID ;
END//

DROP PROCEDURE IF EXISTS `section_update`//
CREATE PROCEDURE `section_update`(courseID varchar(8),secID varchar(8), section_semester varchar(6), section_year decimal(4,0), section_building varchar(15), section_room_num varchar(7), section_time_slot_ID varchar(4))
BEGIN
    UPDATE section
    SET courseID=course_ID
    AND secID=sec_ID
    AND section_semester=semester
    AND section_year=year
    AND section_buiding=building
    AND section_room_num=room_num
    AND section_time_slot_ID=time_slot_ID;
END//

DROP PROCEDURE IF EXISTS `section_by_semester`//
CREATE PROCEDURE `section_by_semester`(semester_ varchar(6))
BEGIN
  SELECT *
  FROM section
  WHERE section.semester = semester_;
END//

DROP PROCEDURE IF EXISTS `student_create`//
CREATE PROCEDURE `student_create`(s_ID varchar(5), fName varchar(20), lName varchar(20), deptName varchar(20), creds decimal(3,0))
BEGIN
    INSERT INTO student
    VALUES(s_ID , fName, lName, deptName, creds) ;
END//

DROP PROCEDURE IF EXISTS `student_read`//
CREATE PROCEDURE `student_read`(s_ID varchar(5))
BEGIN
    SELECT * FROM student WHERE
    s_ID = student.ID ;
END//

DROP PROCEDURE IF EXISTS `student_update`//
CREATE PROCEDURE `student_update`(s_ID varchar(5),fName varchar(20), lName varchar(20), deptName varchar(20), creds decimal(3,0) )
BEGIN
    UPDATE student SET
    name_first = fName,
    name_last = lName, 
    dept_name = deptName,
    tot_cred = creds
    
     WHERE student.ID = s_ID;
END//

DROP PROCEDURE IF EXISTS `student_drop`//
CREATE PROCEDURE `student_drop`(s_ID varchar(5))
BEGIN
    DELETE FROM student WHERE 
    s_ID = student.ID ;
END//

DROP PROCEDURE IF EXISTS `student_read_all`//
CREATE PROCEDURE `student_read_all`()
BEGIN
    SELECT * FROM student ;
END//

DROP PROCEDURE IF EXISTS `takes_update_grade`//
CREATE PROCEDURE `takes_update_grade`(stud_ID varchar(5), crs_ID varchar(8), section_ID varchar(8), sem varchar(6), takesYear decimal(4,0), newGrade varchar(2))
BEGIN
    UPDATE takes
    SET grade = newGrade WHERE 
    stud_ID = takes.student_ID AND crs_ID = takes.course_ID AND section_ID = takes.sec_ID AND sem = takes.semester AND takesYear = takes.year; 
END//

DROP PROCEDURE IF EXISTS `takes_update`//
CREATE PROCEDURE `takes_update`(stud_ID varchar(5), old_crs_ID varchar(8), new_crs_ID varchar(8), section_ID varchar(8), sem varchar(6), takesYear decimal(4,0), newGrade varchar(2))
BEGIN
   UPDATE takes
    SET course_ID = new_crs_ID,
        sec_ID = section_ID,
        semester = sem,
        year = takesYear,
        grade = newGrade
    WHERE student_ID = stud_ID 
      AND course_ID = old_crs_ID;
END//


DROP PROCEDURE IF EXISTS `takes_enroll`//
CREATE PROCEDURE `takes_enroll`(stud_ID varchar(5), crs_ID varchar(8), section_ID varchar(8), sem varchar(6), takesYear decimal(4,0), newGrade varchar(2))
BEGIN
    INSERT INTO takes
    VALUES(stud_ID , crs_ID, section_ID, sem, takesYear, newGrade) ;
END//

DROP PROCEDURE IF EXISTS `takes_drop`//
CREATE PROCEDURE `takes_drop`(stud_ID varchar(5), crs_ID varchar(8), section_ID varchar(8), sem varchar(6), takesYear decimal(4,0))
BEGIN
    DELETE FROM takes WHERE 
    stud_ID = takes.student_ID AND crs_ID = takes.course_ID AND section_ID = takes.sec_ID AND sem = takes.semester AND takesYear = takes.year; 
END//

DROP PROCEDURE IF EXISTS `takes_view_student_classes`//
CREATE PROCEDURE `takes_view_student_classes`(stud_ID varchar(5), sem varchar(6))
BEGIN
    SELECT * FROM takes WHERE
    stud_ID = takes.student_ID AND sem = takes.semester;
END//

DROP PROCEDURE IF EXISTS `takes_read`//
CREATE PROCEDURE `takes_read`()
BEGIN
    SELECT * FROM takes;
END//

DROP PROCEDURE IF EXISTS `takes_one_class`//
CREATE PROCEDURE `takes_one_class`(course_id_ varchar(8))
BEGIN
  SELECT *
  FROM takes
  WHERE takes.course_id = course_id_;
END//

DROP PROCEDURE IF EXISTS `teaches_create`//
CREATE PROCEDURE `teaches_create`(i_ID varchar(5), c_ID varchar(8), s_ID varchar(8), sem varchar(6), teachesYear decimal(4,0))
BEGIN
    INSERT INTO teaches
    VALUES(i_ID , c_ID, s_ID, sem, teachesYear) ;
END//

DROP PROCEDURE IF EXISTS `teaches_update`//
CREATE PROCEDURE `teaches_update`(i_ID varchar(5), c_ID varchar(8), s_ID varchar(8), sem varchar(6), teachesYear decimal(4,0), new_C_ID varchar(8))
BEGIN
    UPDATE teaches
    SET 
        instructor_ID = i_id,
        course_ID = new_C_ID,
        sec_ID = s_ID,
        semester = sem,
        year = teachesYear
    WHERE 
        i_id = teaches.instructor_ID AND c_ID = teaches.course_ID ;
END//

DROP PROCEDURE IF EXISTS `teaches_view_all_classes`//
CREATE PROCEDURE `teaches_view_all_classes`(i_ID varchar(5), sem varchar(6))
BEGIN
    SELECT * FROM teaches WHERE
    i_ID = teaches.instructor_ID AND sem = teaches.semester ;
END//

DROP PROCEDURE IF EXISTS `teaches_read`//
CREATE PROCEDURE `teaches_read`()
BEGIN
    SELECT * FROM teaches ;
END//

DROP PROCEDURE IF EXISTS `teaches_drop`//
CREATE PROCEDURE `teaches_drop`(i_ID varchar(5), c_ID varchar(8), s_ID varchar(8), sem varchar(6), teachesYear decimal(4,0))
BEGIN
    DELETE FROM teaches WHERE 
    i_ID = teaches.instructor_ID AND c_ID = teaches.course_ID AND s_ID = teaches.sec_ID AND sem = teaches.semester AND teachesYear = teaches.year ;
END//

DROP PROCEDURE IF EXISTS `time_slot_create`//
CREATE PROCEDURE `time_slot_create`(t_ID varchar(4), day varchar(1), s_hr float(2,0), s_min decimal(2,0), e_hr decimal(2,0), e_min decimal(2,0))
BEGIN
    INSERT INTO time_slot
    VALUES(t_ID, day, s_hr, s_min, e_hr, e_min) ;
END//

DROP PROCEDURE IF EXISTS `time_slot_read`//
CREATE PROCEDURE `time_slot_read`(t_ID varchar(4), day varchar(1), s_hr float(2,0), s_min decimal(2,0))
BEGIN
    SELECT * FROM time_slot WHERE
    t_ID = time_slot.time_slot_ID AND day = time_slot.day AND s_hr = time_slot.start_hr AND s_min = time_slot.start_min;
END//

DROP PROCEDURE IF EXISTS `time_slot_read_all`//
CREATE PROCEDURE `time_slot_read_all`()
BEGIN
    SELECT * FROM time_slot ;
END//

DROP PROCEDURE IF EXISTS `time_slot_drop`//
CREATE PROCEDURE `time_slot_drop`(t_ID varchar(4), day varchar(1), s_hr float(2,0), s_min decimal(2,0))
BEGIN
    DELETE FROM time_slot WHERE 
     t_ID = time_slot.time_slot_ID AND day = time_slot.day AND s_hr = time_slot.start_hr AND s_min = time_slot.start_min  ;
END//

DROP PROCEDURE IF EXISTS `time_slot_update`//
CREATE PROCEDURE `time_slot_update`(t_ID varchar(4), day varchar(1), s_hr float(2,0), s_min decimal(2,0), e_hr decimal(2,0), e_min decimal(2,0))
BEGIN
    UPDATE time_slot 
    SET 
        end_hr = e_hr, 
        end_min = e_min
    WHERE 
        time_slot_ID = t_ID 
        AND day = day 
        AND start_hr = s_hr 
        AND start_min = s_min;
END//

DELIMITER ;
