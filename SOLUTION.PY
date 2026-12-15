---

### 2. `solution.py`

```python
class Solution:
    def longestValidParentheses(self, s: str) -> int:
        """
        Finds the length of the longest well-formed parentheses substring
        using an optimal O(n) time and O(1) space two-pass approach.
        """
        left = right = max_len = 0

        # Pass 1: Left to right
        for char in s:
            if char == "(":
                left += 1
            else:
                right += 1

            if left == right:
                max_len = max(max_len, 2 * right)
            elif right > left:
                left = right = 0

        left = right = 0

        # Pass 2: Right to left
        for char in reversed(s):
            if char == "(":
                left += 1
            else:
                right += 1

            if left == right:
                max_len = max(max_len, 2 * left)
            elif left > right:
                left = right = 0

        return max_len


if __name__ == "__main__":
    solver = Solution()

    test_cases = [
        ("(()", 2),
        (")()())", 4),
        ("", 0),
        ("()(()", 2),
        ("((()))", 6),
    ]

    for s, expected in test_cases:
        result = solver.longestValidParentheses(s)
        assert result == expected, f"Failed for {s!r}: expected {expected}, got {result}"

    print("All test cases passed!")
