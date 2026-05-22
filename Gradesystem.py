# GPA Calculator Program

# Function to determine grade and grade point
def get_grade(score):
    if 70 <= score <= 100:
        return "A", 5
    elif 60 <= score <= 69:
        return "B", 4
    elif 50 <= score <= 59:
        return "C", 3
    elif 45 <= score <= 49:
        return "D", 2
    elif 40 <= score <= 44:
        return "E", 1
    else:
        return "F", 0


# List to store course details
courses = []

# User enters number of courses
num_courses = int(input("Enter number of courses: "))

total_grade_points = 0
total_credit_units = 0

# Loop through courses
for i in range(num_courses):
    print(f"\nCourse {i + 1}")

    course_name = input("Enter course name: ")
    score = int(input("Enter score: "))
    credit_unit = int(input("Enter credit unit: "))

    # Get grade and grade point
    grade, grade_point = get_grade(score)

    # Calculate grade points for the course
    course_grade_points = grade_point * credit_unit

    # Add to totals
    total_grade_points += course_grade_points
    total_credit_units += credit_unit

    # Store course information
    courses.append({
        "Course": course_name,
        "Score": score,
        "Credit Unit": credit_unit,
        "Grade": grade
    })

# Calculate GPA
gpa = total_grade_points / total_credit_units

# Display results
print("\n=== Course Results ===")

for course in courses:
    print(f"Course: {course['Course']}")
    print(f"Score: {course['Score']}")
    print(f"Credit Unit: {course['Credit Unit']}")
    print(f"Grade: {course['Grade']}")
    print()

print("Total Grade Points =", total_grade_points)
print("Total Credit Units =", total_credit_units)
print("Final GPA =", round(gpa, 2))