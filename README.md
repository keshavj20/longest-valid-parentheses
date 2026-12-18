# Longest Valid Parentheses

A Python solution to find the length of the longest well-formed parentheses substring.

## Algorithm

Scan the string once while maintaining a stack of indices. The stack begins with a sentinel index (`-1`), which marks the boundary before a valid run. For each closing parenthesis, pop a matching opening index; if no matching opening remains, set the current index as the new boundary. Otherwise, the distance from the current index to the stack's top gives the valid substring length ending there.

- Time: O(n)
- Auxiliary space: O(n)

## Run

```bash
python solution.py
```

## Test

```bash
python -m unittest -v
```

The `longest_valid_parentheses(s)` function in `solution.py` returns the required length.
