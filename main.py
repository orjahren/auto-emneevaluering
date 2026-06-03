from typing import List
from course_codes import CourseCode, Level, SemesterCode, VortexCourse, get_relevant_courses

SEMESTER: SemesterCode = "h25"


def get_courses(levels: List[Level] = ["bachelor", "master"]) -> List[VortexCourse]:
    """
    Hent relevante kurs for KE basert på semester og nivå.
    """
    BLACKLISTED_COURSES: List[CourseCode] = [
        "IN3280",  # Forskerlinja 1
        "IN5360",  # Forskerlinja 2
        "IN2160"  # Probabilistisk maskinlæring, kommer med på filteret :shrug: Tror det er et nytt emne
        "IN-GEO1900",  # 1900 edge case
        "IN-KJM1900",  # 1900 edge case
        "IN1900",  # 1900 edge case
        "IN-GEO1900"  # 1900 edge case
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
