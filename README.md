# SOLUTION
Constraints   0 <= s.length <= 3 * 10^4s[i] is '(' or ')'Approach: Two-Pass Counter ($O(n)$ Time, $O(1)$ Space)Instead of using auxiliary data structures like a stack or DP array, we can track the count of open (left) and close (right) parentheses in two linear passes:Left-to-Right Pass: Increment left for '(' and right for ')'. Whenever left == right, a valid substring is found, so update max_len = max(max_len, 2 * right). If right > left, the substring becomes invalid and counters reset to 0.Right-to-Left Pass: Handles cases where extra unmatched '(' prevent left == right during the forward pass (e.g., "(()"). The logic mirrors the first pass, resetting counters whenever left > right.Complexity AnalysisTime Complexity: $\mathcal{O}(n)$ — The string is traversed twice linearly.Space Complexity: $\mathcal{O}(1)$ — Only constant integer variables are allocated.
# Longest Valid Parentheses

**Difficulty:** Hard  
**Platform:** LeetCode (#32)  
**Topics:** String, Dynamic Programming, Stack, Two Pointers  

## Problem Statement

Given a string containing just the characters `'('` and `')'`, return the length of the longest valid (well-formed) parentheses substring.

### Examples

**Example 1:**
```text
Input: s = "(()"
Output: 2
Explanation: The longest valid parentheses substring is "()".

