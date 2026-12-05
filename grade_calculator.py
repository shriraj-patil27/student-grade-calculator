
# Student Grade Calculator

print("===== Student Grade Calculator =====")

name = input("Enter Student Name: ")

subjects = ["English", "Maths", "Science", "Computer", "English Communication"]

marks = []

for subject in subjects:
    while True:
        try:
            score = float(input(f"Enter marks for {subject} (0-100): "))

            if 0 <= score <= 100:
                marks.append(score)
                break
            else:
                print("Please enter marks between 0 and 100.")

        except ValueError:
            print("Please enter a valid number.")

total = sum(marks)
percentage = total / len(subjects)

if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 40:
    grade = "D"
else:
    grade = "F"

print("\n===== Student Result =====")
print("Student Name:", name)
print("Total Marks:", total, "/ 500")
print("Percentage:", round(percentage, 2), "%")
print("Grade:", grade)

if grade == "F":
    print("Result: Fail")
else:
    print("Result: Pass")
