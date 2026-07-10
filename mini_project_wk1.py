#CLASS SN : B20
# score_analyzer.py
"""
Student Score Analyzer - Week 1 Project
Calculates average of 3 scores and determines pass/fail.
"""

def get_score(input_text):
    # Keeps asking until the user provides a valid number between 0 and 100
    while True:
        try:
            score = float(input(input_text))  # Convert input to a decimal number
            if 0 <= score <= 100:
                return score                  # Valid score, return it to the main program
            else:
                print("Score must be between 0 and 100. Try again.")
        except ValueError:
            print("Please enter a valid number.") # Catches non-number inputs like text

def start():
    print("=== Student Score Analyzer ===")
    
    # Outer loop to process multiple students (Bonus Requirement)
    while True:
        print("\n-----New Student-----")
        
        # Collect 3 valid scores using our function
        score1 = get_score("Enter score 1 (0-100): ")
        score2 = get_score("Enter score 2 (0-100): ")
        score3 = get_score("Enter score 3 (0-100): ")

        # Calculate the average
        average = (score1 + score2 + score3) / 3

        # Check if student passed (50 or above)
        if average >= 50:
            status = "PASS"
        else:
            status = "FAIL"

        # Print formatted results to 2 decimal places
        print("\n--- Results Summary ---")
        print(f"Score 1: {score1:.2f}")
        print(f"Score 2: {score2:.2f}")
        print(f"Score 3: {score3:.2f}")
        print(f"Average: {average:.2f}")
        print(f"Result:  {status}")
        print("========================")
        
        # Ask to continue or exit the program
        another = input("\nAnother student? y/n: ").strip().lower()
        if another != 'y':
            print("Exiting Student Score Analyzer. Goodbye!")
            break

# Start the program
start()