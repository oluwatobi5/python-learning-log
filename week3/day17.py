# Reusable GPA converter
def get_point(score):
    if score < 0 or score > 100:
        print("Invalid Score!")
        return
    if score >= 70:
        return 5
    elif score >= 60:
        return 4
    elif score >= 50:
        return 3
    elif score >= 45:
        return 2
    elif score >= 40:
        return 1
    else:
        return 0

print(get_point(40))