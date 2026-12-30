# LeetCode 1207 – Unique Number of Occurrences

## 1. Complete Working Code

class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        frequency = {}

        # Count occurrences of each number
        for num in arr:
            frequency[num] = frequency.get(num, 0) + 1

        # Check whether all occurrence counts are unique
        if len(frequency.values()) == len(set(frequency.values())):
            return True
        else:
            return False

## 2. Meaningful Inline Comments

- Dictionary stores each number and its occurrence count.
- `get()` retrieves the existing count or returns 0 for a new number.
- `set()` removes duplicate frequency values.
- Comparing lengths determines whether all frequencies are unique.

## 3. Official LeetCode Problem ID and URL

- **Problem ID:** 1207
- **Title:** Unique Number of Occurrences
- **Difficulty:** Easy
- **URL:** https://leetcode.com/problems/unique-number-of-occurrences/

## 4. Explanation of My Approach

1. Created an empty dictionary to store numbers and their frequencies.
2. Iterated through the input array.
3. Used `frequency.get(num, 0) + 1` to count each number.
4. Extracted all frequency values.
5. Converted the frequency values into a set to remove duplicates.
6. Compared the lengths of the original frequency values and the set.
7. Returned `True` if both lengths were equal; otherwise, returned `False`.

## 5. Difficulty Faced

- Initially struggled to understand dictionary-based frequency counting.
- Had difficulty understanding how `dict.get()` updates existing counts.
- Needed clarification on how Python sets remove duplicate values.
- Initially placed the uniqueness condition inside the loop instead of after it.
- Initially used lowercase `false` instead of Python's `False`.

**Learning outcome:** Understood dictionary frequency counting, set operations, and how to validate whether occurrence counts are unique.
