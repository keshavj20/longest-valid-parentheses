"""Find the length of the longest valid parentheses substring."""


def longest_valid_parentheses(s: str) -> int:
    """Return the longest well-formed parentheses substring length.

    Runs in O(n) time and uses O(n) auxiliary space.
    """
    longest = 0
    # The stack stores indices of unmatched '(' and the last unmatched ')'.
    stack = [-1]

    for index, char in enumerate(s):
        if char == "(":
            stack.append(index)
        else:
            stack.pop()
            if not stack:
                stack.append(index)
            else:
                longest = max(longest, index - stack[-1])

    return longest


if __name__ == "__main__":
    examples = ["(()", ")()())", ""]
    for value in examples:
        print(f"{value!r} -> {longest_valid_parentheses(value)}")
