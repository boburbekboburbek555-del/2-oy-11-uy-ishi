grades = (5, 4, 3, 5, 2, 4, 5, 3, 4, 5)

grade_5_count = 0
grade_4_count = 0
grade_3_count = 0
grade_2_count = 0
total = 0
count = 0

for grade in grades:
    if grade == 5:
        grade_5_count += 1
    elif grade == 4:
        grade_4_count += 1
    elif grade == 3:
        grade_3_count += 1
    elif grade == 2:
        grade_2_count += 1

    total += grade
    count += 1

print("5 baho olganlar:", grade_5_count)
print("4 baho olganlar:", grade_4_count)
print("3 baho olganlar:", grade_3_count)
print("2 baho olganlar:", grade_2_count)
print("O'rtacha baho:", total / count)
