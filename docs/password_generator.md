# Password Generator (password_generator.py)

This file contains the core backtracking algorithm used to generate valid passwords.

It applies multiple constraints during construction:
- First character must be a letter  
- At least one capital, small letter, digit, and symbol  
- Maximum of two capital letters  
- Maximum of two symbols  

The algorithm uses recursive backtracking with look-ahead pruning to avoid exploring invalid combinations, significantly improving efficiency over brute force.

---

## Source Code: PasswordGenerator Class

::: password_generator.PasswordGenerator
