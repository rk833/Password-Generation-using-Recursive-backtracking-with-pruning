# Implementation

The system is divided into two main files:

- `main.py` – User interface, execution, efficiency analysis  
- `password_generator.py` – Core backtracking algorithm  

---

## Core Recursive Function

The algorithm builds passwords recursively and tracks:

- Position
- Capital count
- Small count
- Digit count
- Symbol count

Each recursive call counts as one attempt.

Pruning is applied before expanding further.

---

## Modules Used

- `time` – execution time measurement  
- `password_generator` – algorithm module  
