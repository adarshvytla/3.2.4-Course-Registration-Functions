class Student:
    def __init__(self, first, last):
        self.first_name = first
        self.last_name = last
        self.courses = []

    def get_name(self):
        full = self.first_name + " " + self.last_name
        return full

    def add_course(self, course_object):
        self.courses.append(course_object)