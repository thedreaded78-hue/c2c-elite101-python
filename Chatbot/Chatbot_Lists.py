import random

saved_questions = {
    'First Name':'',
    'Middle Name':'',
    'Last Name':'',
    'Ethnicity':'',
    'Gender':'',
    'Grade of Student':'',
    'ZipCode':'',
    'Average Household Income':'',
    'Type of school you prefer to work in':'',
    'Position Applying for':'',
    'Does your child do sports?':'',
    'Is your child very acedemic?':'',
    'Does your child do arts (music, art, dance, theatre, etc.)':'',
}

no_possibilities = {
    "no", "nope", "nah", "not a chance", "no way", "no thank you",
    "sorry but no", "I'm afraid not", "unfortunately no", "I have to decline",
    "I don't think so", "maybe not", "probably not", "I'd rather not",
    "I'm booked", "I have something else", "I'm not available", "too busy",
    "I've got too much on my plate", "I'm slammed", "maybe another time",
    "another time might work", "I'll take a raincheck", "perhaps next season"
}

yes_possibilities = {
    "yes", "yeah", "yep", "yup", "sure", "okay", "ok", "absolutely",
    "definitely", "of course", "for sure", "totally", "you bet",
    "indeed", "affirmative", "roger", "sounds good", "perfect",
    "great", "awesome", "let's do it", "I'm in", "count me in",
    "ya", "yea", "ye", "yah", "yeh", "uh-huh", "mhm", "uh huh",
    "ya", "yaaas", "yasss", "yeppers", "yuppers", "yessir", "yessum"
}

Ethnicities = {
    "Hispanic", "Latino", "American Indian", "Alaska Native", "Asian",
    "Black", "African American", "Middle Eastern", "North African",
    "Native Hawaiian", "Pacific Islander", "White", "Other"
}

Sex = {
    "Male", "Female", "Other",
}

positions_in_education = [
    "Teacher", "Principal", "Vice Principal", "School Counselor", "Librarian",
    "Teaching Assistant", "Special Education Teacher", "Substitute Teacher",
    "Curriculum Developer", "Instructional Coordinator", "Dean of Students",
    "College Professor", "Academic Advisor", "Registrar", "Speech Language Pathologist",
    "Athletics Coach", "Tutor", "Day Care Teacher", "ESL Teacher", "School Bus Driver",
    "School Secretary", "School Crossing Guard", "Janitor/Custodian", "Facilities Manager",
    "IT Support Specialist", "Food Service Worker", "Nurse", "Administrative Assistant",
    "Career Counselor", "Training and Development Coordinator"
]

grades = [
    "Pre-K", "Pre-Kindergarten", "PK", "Kindergarten", "K",
    "1st", "1st Grade", "1", "2nd", "2nd Grade", "2",
    "3rd", "3rd Grade", "3", "4th", "4th Grade", "4",
    "5th", "5th Grade", "5", "6th", "6th Grade", "6",
    "7th", "7th Grade", "7", "8th", "8th Grade", "8",
    "9th", "9th Grade", "9", "Freshman", "10th", "10th Grade", "10", "Sophomore",
    "11th", "11th Grade", "11", "Junior", "12th", "12th Grade", "12", "Senior",
]

gradeschool = [
    "Pre-K", "Kindergarten", "Elementary", "Elementary School", "Middle School",
    "Middle", "Junior High", "Junior HighSchool", "Junior High School", "Highschool", "HighSchool"
]

fictional_schools = [
    "Alderwood Academy", "Brenton School", "Cedar Ridge Institute", "Dunham School",
    "Elmbridge School", "Fairview Academy", "Glenwood Institute", "Harlow School",
    "Ivybrook Academy", "Jamestown School", "Kingsley Institute", "Lakeside School",
    "Morton Academy", "Norfolk School", "Oxfordshire Institute", "Pembroke School",
    "Quincy Academy", "Ridgewood School", "Summit Institute", "Talbot School",
    "Unionville Academy", "Vale School", "Weston Institute", "Yorktown School",
    "Ashcroft Academy", "Briarwood School", "Clifton Institute", "Dover School",
    "Everly Academy", "Fallsbridge School", "Greystone Institute", "Havenwood School",
    "Ironwood Academy", "Jefferson School", "Kelvin Institute"
]

def _parse_int_from_string(s):
    try:
        if s is None:
            return None
        s = str(s)
        digits = "".join(ch for ch in s if ch.isdigit())
        return int(digits) if digits else None
    except Exception:
        return None

def get_school_recommendations(saved=None):
    saved = saved if saved is not None else saved_questions

    if "9" in saved.get("Grade of Student") and saved.get("Grade of Student") >= "9":
        saved["Grade of Student"] = "Highschool"
    elif "6" in saved.get("Grade of Student") and saved.get("Grade of Student") >= "6" and saved.get("Grade of Student") < "9":
        saved["Grade of Student"] = "Middle"
    elif "5" in saved.get("Grade of Student") and saved.get("Grade of Student") <= "5" and saved.get("Grade of Student") >= "1":
        saved["Grade of Student"] = "Elementary"
    elif "K" in saved.get("Grade of Student") or "Kindergarten" in saved.get("Grade of Student"):
        saved["Grade of Student"] = "Kindergarten"

    grade = saved.get("Grade of Student") or saved.get("Type of school you prefer to work in") or "Unknown"
    zipcode = saved.get("ZipCode", "")
    ethnicity = saved.get("Ethnicity", "Residents")
    income_raw = saved.get("Average Household Income", "")
    income = _parse_int_from_string(income_raw)

    percent_text = f"{random.randint(50, 70)}% of the school's students are {ethnicity.lower()}"
    avg_income = random.randint(max(0, income - 1000), income + 1000) if income is not None else "N/A"

    return {
        "School Name": random.choice(fictional_schools),
        "School Type": grade,
        "School Zipcode": zipcode,
        "Percent of Ethnicity": percent_text,
        "Average Income of Families in School": avg_income,
        "School Average Test Scores": str(random.randint(60, 100)) + "%",
        "School Rating": str(random.randint(1, 10)) + "/10",
        "School Sports Programs": random.choice(["Strong", "Average", "Weak", "None"]),
        "School Arts Programs": random.choice(["Strong", "Average", "Weak", "None"]),
        "School Academic Programs": random.choice(["Strong", "Average", "Weak", "None"]),
    }
