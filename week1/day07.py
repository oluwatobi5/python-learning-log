# Grade Point Calculator

score = float(input("Enter your score (0-100): ").strip())
course_units = int(input("Enter the number of course units: ").strip())

if score >= 70:
    points_earned = 5
elif score >= 60:
    points_earned = 4
elif score >= 50:
    points_earned = 3
elif score >= 45:
    points_earned = 2
elif score >= 40:
    points_earned = 1
else:
    points_earned = 0

total_points_earned = points_earned * course_units

print(f"With a score of {score} for a course of {course_units} unit(s) you earned a total of {total_points_earned} points")