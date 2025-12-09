students = int(input("Enter number of students: "))

total_scores_all = 0
total_tests_all = students * 5

for i in range(students):
    print("\nStudent", i + 1)
    total = 0

    for t in range(5):
        score = float(input(" Enter test score: "))
        total += score

    avg = total / 5
    print(" Average score:", avg)

    total_scores_all += total

class_average = total_scores_all / total_tests_all
print("\nOverall class average:", class_average)
