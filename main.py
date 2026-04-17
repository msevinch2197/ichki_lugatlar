def average_grades(d):
    result = {}
    for student, subjects in d.items():
        avg = sum(subjects.values()) / len(subjects)
        result[student] = avg
    return result

def top_student(d):
    averages = average_grades(d)
    return max(averages, key=averages.get)

# test
students = {
    'Ali': {'math': 85, 'science': 90},
    'Vali': {'math': 78, 'science': 82}
}

print(average_grades(students))
print(top_student(students))
