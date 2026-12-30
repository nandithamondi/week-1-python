def calculate_average(m1, m2, m3):
    average = (m1+m2+m3)/3
    return average

def calculate_grade(avg):
    if avg>=90:
        return "A"
    elif avg>=80:
        return "B"
    elif avg>=70:
        return "C"
    elif avg>=60:
        return "D"
    else:
        return "F"

m1 = float(input("Enter marks in subject 1: "))
m2 = float(input("Enter marks in subject 2: "))
m3 = float(input("Enter marks in subject 3: "))

avg = calculate_average(m1, m2, m3)
grade = calculate_grade(avg)

print("Average Marks: ", avg)
print("Student grade: ", grade)
