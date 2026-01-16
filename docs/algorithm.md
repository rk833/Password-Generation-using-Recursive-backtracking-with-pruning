# Algorithm Overview

The password generator uses **recursive backtracking** to build passwords character by character.

At each step, constraints are checked:

- Max 2 capital letters  
- Max 2 special symbols  
- Must include all character types  
- Must start with a letter  

If a constraint is violated, the branch is **terminated early (pruned)**.

---

## Pruning Strategy

The algorithm stops exploring a branch when:

- Capital letters > 2  
- Special symbols > 2  
- Remaining positions cannot satisfy missing categories  

This significantly reduces unnecessary attempts.

---

## Why Backtracking?

Backtracking is ideal because:

- The problem is combinational  
- Constraints can be applied early  
- Invalid paths are eliminated immediately  
