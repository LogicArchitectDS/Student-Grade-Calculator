def determine_grade(score):
    if score >= 90:
        return "A", "Outstanding! You've mastered this material."
    elif score >= 80:
        return "B", "Great job! Your hard work is clearly paying off."
    elif score >= 70:
        return "C", "Good effort! You have a solid foundation here."
    elif score >= 60:
        return "D", "You passed! A bit more focus will help you soar."
    else:
        return "F", "Don't give up. Every mistake is a stepping stone to learning."

def get_valid_input():
    while True:
        try:
            user_input = input("Enter the student's marks (0-100): ")
            marks = float(user_input)
            
            if 0 <= marks <= 100:
                return marks
            else:
                print("⚠️ Invalid range. Please enter a number between 0 and 100.")
        except ValueError:
            print("❌ Invalid input. Please enter a numerical value.")

def main():
    print("--- Student Grade Portal ---")
    student_marks = get_valid_input()
    grade, message = determine_grade(student_marks)
    print("-" * 30)
    print(f"Final Grade: {grade}")
    print(f"Message: {message}")
    print("-" * 30)

if __name__ == "__main__":
    main()