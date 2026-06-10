from typing import List
from course_codes import CourseCode, Level, SemesterCode, VortexCourse, get_relevant_courses

SEMESTER: SemesterCode = "v26"


def get_courses(levels: List[Level] = ["bachelor", "master"]) -> List[VortexCourse]:
    """
    Hent relevante kurs for KE basert på semester og nivå.
    """
    BLACKLISTED_COURSES: List[CourseCode] = [
    ]

    return get_relevant_courses(
        SEMESTER, levels, BLACKLISTED_COURSES)


courses = get_courses()
for course in courses:
    print(course)
print("Total courses:", len(courses))

# sort by bachelor first, then master, then by code
courses.sort(key=lambda c: (c.level, c.code))

# write courses to a JS array
with open("courses.js", "w") as f:
    f.write("const courses = [\n")
    for course in courses:
        f.write(
            f"  {{ code: '{course.code}', name: '{course.name}', level: '{course.level}', semester: '{course.semester}' }},\n")
    f.write("];\n")
    f.write("export default courses;\n")
