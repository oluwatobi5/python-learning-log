# Muilti-course CGPA calculator

no_of_courses = int(input("How many courses did you take? "))

total_units = 0
total_points = 0

while no_of_courses > 0:
    course_code = input("Enter the course code: ").strip()
    score = float(input(f"Enter your score for {course_code}: ").strip())
    unit = int(input("How many units? ").strip())

    total_units += unit 
    if score >= 70:
        point = 5
    elif score >= 60:
        point = 4
    elif score >= 50:
        point = 3
    elif score >= 45:
        point = 2
    elif score >= 40:
        point = 1
    else:
        point = 0
    
    total_points += point * unit

    no_of_courses -= 1

gpa = total_points / total_units

print(f"Your GPA: {gpa:.2f}")
