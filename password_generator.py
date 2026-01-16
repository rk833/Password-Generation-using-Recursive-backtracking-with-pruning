# Password Generator class

class PasswordGenerator:
    """
    Generates secure passwords with letters, digits, and symbols
    using recursive backtracking.
    """

    def __init__(self):
        """Initialize character sets, metrics, and counters."""
        # Character sets
        self.capital_letters = ['A', 'B', 'C', 'D', 'E']
        self.small_letters = ['a', 'b', 'c', 'd', 'e']
        self.digits = ['1', '2', '3', '4', '5']
        self.symbols = ['$', '&', '%']
        
        # Character Set Metrics for Efficiency Calculation
        self.K_TOTAL = len(self.capital_letters) + len(self.small_letters) + \
                       len(self.digits) + len(self.symbols) # Total size: 18
        
        self.K_START = len(self.capital_letters) + len(self.small_letters) # Starting size: 10
        
        self.results = []
        self.attempts = 0  # Total brute force attempts

    # Function to get and validate password length from user
    def get_password_length(self):
        """Prompt user for password length and validate input."""
        while True:
            user_input = input("Enter password length (minimum 4): ")
            # Check if input contains only numbers
            if not user_input.isdigit():
                print("Invalid input! Please enter a positive number.")
                continue

            password_length = int(user_input)
            # Password must be long enough
            if password_length < 4:
                print("Password length too short. Minimum length is 4.")
                continue

            return password_length

    # Generate passwords using backtracking
    def generate_passwords(self, password_length):
        """Generate all valid passwords of the given length."""
        self.results = []  # List to store valid passwords
        self.attempts = 0  # Reset attempts before generation
        self._generate("", 0, password_length, 0, 0, 0, 0)
        return self.results

    # Recursive backtracking function
    def _generate(self, password, position, password_length,
                      cap_count, small_count, digit_count, symbol_count):
        """Recursive backtracking helper for password generation."""

        # Count every recursive call as one attempt
        self.attempts += 1

        # Pruning: too many capital letters or symbols
        if cap_count > 2 or symbol_count > 2:
            return

        # Pruning: check if remaining positions can still satisfy rules
        remaining = password_length - position
        missing = 0
        if cap_count == 0:  
            missing += 1
        if small_count == 0:
            missing += 1
        if digit_count == 0:
            missing += 1
        if symbol_count == 0:
            missing += 1
        if remaining < missing:     #look ahead pruning
            return

        # Base case: password complete
        if position == password_length:
            # Check if all categories are represented
            if (cap_count >= 1 and small_count >= 1 and
                digit_count >= 1 and symbol_count >= 1):
                self.results.append(password)
            return

        # First character must be a letter
        if position == 0:
            # Try capital letters
            for letter in self.capital_letters:
                self._generate(password + letter, position + 1, password_length,
                               cap_count + 1, small_count, digit_count, symbol_count)

            # Try small letters
            for letter in self.small_letters:
                self._generate(password + letter, position + 1, password_length,
                               cap_count, small_count + 1, digit_count, symbol_count)

        # Remaining characters
        else:
            # Capital letters (maximum 2 allowed)
            if cap_count < 2:
                for letter in self.capital_letters:
                    self._generate(password + letter, position + 1, password_length,
                                   cap_count + 1, small_count, digit_count, symbol_count)

            # Small letters (no limit)
            for letter in self.small_letters:
                self._generate(password + letter, position + 1, password_length,
                               cap_count, small_count + 1, digit_count, symbol_count)

            # Digits (no limit)
            for number in self.digits:
                self._generate(password + number, position + 1, password_length,
                               cap_count, small_count, digit_count + 1, symbol_count)

            # Special symbols (maximum 2 allowed)
            if symbol_count < 2:
                for symbol in self.symbols:
                    self._generate(password + symbol, position + 1, password_length,
                                   cap_count, small_count, digit_count, symbol_count + 1)

    # Function to save passwords to a file
    def save_passwords_to_file(self, passwords, password_length):
        """Save generated passwords to a text file."""
        filename = f"password_length_{password_length}.txt"
        with open(filename, "w") as file:
            for index, password in enumerate(passwords, start=1):
                file.write(f"{index} {password}\n")

        print(f"\n{len(passwords)} passwords saved to '{filename}'")