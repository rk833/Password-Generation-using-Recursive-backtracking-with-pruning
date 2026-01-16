"""
Password Generator (Task 1.2)

Generates all valid passwords based on user input length
and predefined rules, with efficiency analysis.
"""
import time
from password_generator import PasswordGenerator

def calculate_brute_force_baseline(password_length, K_TOTAL, K_START):
    """
    Compute worst-case brute-force attempts for comparison.
    """
    if password_length < 1:
        return 0
    if password_length == 1:
        return K_START
        
    return K_START * (K_TOTAL ** (password_length - 1))

def main():
    """
    Run the password generator, measure efficiency, and save results.
    """
    print("\nPASSWORD GENERATOR")
    print("\nPassword Rules:")
    print("Must include at least one: Capital, Lowercase, Digit, Special Symbol")
    print("Must start with a letter (capital or lowercase)")
    print("Maximum 2 capital letters allowed")
    print("Maximum 2 special symbols allowed\n")

    # Create PasswordGenerator object
    generator = PasswordGenerator()

    # Ask user for password length
    password_length = generator.get_password_length()

    # Generate passwords and measure time
    start_time = time.time()
    print(f"\nGenerating passwords of length {password_length}...\n")
    passwords = generator.generate_passwords(password_length)

    # end time measurement
    end_time = time.time()
    execution_time = end_time - start_time

    # Sort passwords 
    passwords.sort()

    # Efficiency Analysis
    actual_attempts = generator.attempts
    
    K_TOTAL = generator.K_TOTAL
    K_START = generator.K_START
    
    worst_case_attempts = calculate_brute_force_baseline(password_length, K_TOTAL, K_START)
    
    # Calculate the percentage reduction in attempts due to pruning
    if worst_case_attempts > 0:
        efficiency_ratio = (1 - (actual_attempts / worst_case_attempts)) * 100
    else:
        efficiency_ratio = 0

    # Display efficiency metrics 
    print("EFFICIENCY METRICS (PROOF OF OPTIMALITY\n)".center(70))
    print(f" • Total Brute Force (Worst-Case) Attempts: {worst_case_attempts:,.0f}")
    print(f" • Total Actual Backtracking Attempts:  {actual_attempts:,.0f}")
    print(f" • Total Valid Passwords Found: {len(passwords):,d}")
    print(f" • Efficiency Gained by Pruning: {efficiency_ratio:.2f}%")
    print(f" • Execution Time: {execution_time:.4f} seconds")
    
    # Show sample output
    print(f"\nTotal brute force attempts tried: {generator.attempts}")
    print(f"Total valid passwords generated: {len(passwords)}")
    print("\nFirst 10 passwords:")

    for i in range(min(10, len(passwords))):
        print(f"{i+1:5d} {passwords[i]}")

    if len(passwords) > 10:
        print(f" ... (complete list saved in password_length_{password_length}.txt)")

    # Save passwords to file
    generator.save_passwords_to_file(passwords, password_length)

if __name__ == "__main__":
    main()