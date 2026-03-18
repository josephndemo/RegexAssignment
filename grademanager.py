def manage_grades(student_scores):
    # Convert names to uppercase
    student_scores_upper = {name.upper(): score for name, score in student_scores.items()}
    
    # Calculate average score
    total_scores = sum(student_scores_upper.values())
    number_of_students = len(student_scores_upper)
    average_score = total_scores / number_of_students
    
    # Find highest score and top student
    top_student = max(student_scores_upper, key=student_scores_upper.get)
    highest_score = student_scores_upper[top_student]
    
    # Display results
    print("\n--- Results ---")
    print("Student Scores:", student_scores_upper)
    print(f"Average Score: {average_score:.2f}")
    print(f"Top Student: {top_student} ({highest_score})")


# Collect user input
students = {}

num = int(input("Enter number of students: "))

for i in range(num):
    name = input(f"Enter name of student {i+1}: ")
    score = float(input(f"Enter score for {name}: "))
    students[name] = score

# Run the program
manage_grades(students)