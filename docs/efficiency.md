# Efficiency Analysis

The program compares:

### Worst-case brute force:

K_START × K_TOTAL^(n-1)

### Actual backtracking attempts:

Measured dynamically during recursion.

---

## Proof of Optimality

Efficiency gain is calculated as:

Efficiency % = (1 - Actual / Worst) × 100

This proves how pruning drastically reduces the search space.

---

## Performance Metrics

- Total attempts  
- Total valid passwords  
- Execution time  
- Efficiency percentage  
