def calculate_grade(avg):
    if avg >= 90:
        return "S"
    elif avg >= 80:
        return "A"
    elif avg >= 65:
        return "B"
    elif avg >= 50:
        return "C"
    elif avg >= 40:
        return "D"
    else:
        return "F"


# Accept student details
name = input("Enter Student Name: ")
department = input("Enter Department: ")
semester = input("Enter Semester: ")

mark1 = float(input("Enter marks in Subject 1: "))
mark2 = float(input("Enter marks in Subject 2: "))
mark3 = float(input("Enter marks in Subject 3: "))

# Calculate average
average = (mark1 + mark2 + mark3) / 3

# Get grade
grade = calculate_grade(average)

# Display output
print("\n----- Student Details -----")
print("Name:", name)
print("Department:", department)
print("Semester:", semester)
print("Average Marks:", round(average, 2))
print("Grade:", grade)
