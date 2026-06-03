from dataclasses import dataclass
from typing import List
import requests
import bs4
import re

type CourseCode = str
# h25, v26, h26, ...
type SemesterCode = str
# bachelor, master, ...
type Level = str


@dataclass
class VortexCourse:
    """
    Klasse som representerer en rad i kurslisten fra Vortex.
    """
    code: CourseCode
    name: str
    level: Level
    semester: SemesterCode


# TODO: Er dette riktig liste?
STEM_PREFIX = ["IN", "INMCT", "INEC"]


def get_level_by_code(course_code: CourseCode) -> Level:
    # Extract trailing digits dynamically
    match = re.search(r'(\d{4})', course_code)
    if not match:
        raise ValueError(f"Course code {course_code} is not valid for KE.")
    number_part = int(match.group(1))
    if 1000 <= number_part < 4000:
        return "bachelor"
    elif 4000 <= number_part < 6000:
        return "master"
    else:
        raise ValueError(f"Course code {course_code} has invalid level.")


def fetch_ifi_courses(semester: SemesterCode, levels: List[Level]) -> List[VortexCourse]:
    base_url = "https://www.uio.no/studier/emner/matnat/ifi/"
    params = f"?filter.semester={semester}"
    if levels:
        params += "".join([f"&filter.level={level}" for level in levels])
    url = base_url + params
    # Fetch and parse with bs4
    res = requests.get(url)
    res.raise_for_status()
    soup = bs4.BeautifulSoup(res.text, "html.parser")
    course_table = soup.select_one("#vrtx-course-description-listing-results")
    course_list = []
    if course_table:
        rows = course_table.find_all("tr")
        for row in rows:
            cells = row.find_all("td")
            if cells and len(cells) >= 1:
                name_cell = cells[0]
                link = name_cell.find("a")
                if link:
                    text = link.get_text(strip=True)
                    code, name = [part.strip() for part in text.split("–", 1)]
                    print(f"Found course: {code} - {name}")
                    course = VortexCourse(
                        code=code,
                        name=name,
                        level=get_level_by_code(code),
                        semester=semester
                    )
                    course_list.append(course)
    return course_list


def get_relevant_courses(semester: SemesterCode, levels: List[Level], blacklist: List[CourseCode]) -> List[VortexCourse]:
    all_courses = fetch_ifi_courses(semester, levels)
    relevant_courses = [course for course in all_courses if any(course.code.startswith(
        prefix) for prefix in STEM_PREFIX) and course.code not in blacklist]
    return relevant_courses
