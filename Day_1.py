# LeetCode 1480 – Running Sum of 1d Array

## 1. Complete Working Code

from typing import List

class Solution:
    def runningSum(self, nums: List[int]) -> List[int]:
        total = 0
        result = []

        # Calculate the cumulative sum
        for i in range(len(nums)):
            total += nums[i]
            result.append(total)

        return result

## 2. Meaningful Inline Comments

- `total = 0`: Initializes the cumulative sum.
- `result = []`: Creates an empty list to store running sums.
- `total += nums[i]`: Adds the current element to the running total.
- `result.append(total)`: Stores the updated cumulative sum.
- `return result`: Returns the final running sum array.

## 3. Imports and Function Definition

- Import: `from typing import List`
- Class: `Solution`
- Function: `runningSum(nums)`

## 4. Official LeetCode Problem

- **Problem ID:** 1480
- **Problem Name:** Running Sum of 1d Array
- **Difficulty:** Easy
- **URL:** https://leetcode.com/problems/running-sum-of-1d-array/

## 5. Concepts Used

- Python Lists
- For Loops
- Accumulator Variables
- List Indexing
- append() Method

## 6. Explanation of My Approach

1. Initialize a variable `total` with zero.
2. Create an empty list called `result`.
3. Iterate through the input array using a for loop.
4. Add each element to the cumulative total.
5. Append the updated total to the result list.
6. Return the result list containing all running sums.

## 7. Expected Output

**Example 1:**

Input:
```python
nums = [1, 2, 3, 4]
```

Output:
```python
[1, 3, 6, 10]
```

**Example 2:**

Input:
```python
nums = [1, 1, 1, 1, 1]
```

Output:
```python
[1, 2, 3, 4, 5]
```

**Example 3:**

Input:
```python
nums = [3, 1, 2, 10, 1]
```

Output:
```python
[3, 4, 6, 16, 17]
```
