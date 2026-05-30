from student import Student
from course import Course

c1 = Course("Computer Science")
c2 = Course("English ")
c3 = Course(" AP Chemistry")
c4 = Course("World History")
c5 = Course("AP Calculus AB")

s1 = Student("Adarsh", "Vytle")
s2 = Student("Bobery", "Parks")
s3 = Student("Bartholomew", "Gates")

s3.add_course(c1.course_name)
s3.add_course(c2.course_name)
s3.add_course(c3.course_name)
s3.add_course(c5.course_name)

student_list = []
student_list.append(s1)
student_list.append(s2)
student_list.append(s3)

print(student_list)

print("\n--- Student Registration ---")
for x in student_list:
    print("Student: " + x.get_name())
    print("Schedule: " + str(x.courses))
    print(" ")