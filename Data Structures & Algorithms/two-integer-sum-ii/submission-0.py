class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers) - 1
        while left < right:
            if numbers[left] + numbers[right] == target:
                return [left+1, right+1]
            else:
                if numbers[left] + numbers[right] > target:
                    right -= 1
                else:
                    left += 1
"""
Your two-pointer approach is correct. Since `numbers` is sorted, moving `right` left decreases the sum, and moving `left` right increases it. When the sum matches, adding 1 to each position correctly returns **1-indexed** indices.

**Complexity:** `O(n)` time and `O(1)` extra space.

A couple of small improvements:

- Compute the sum once per iteration instead of repeating it.
- Add a fallback return (or raise an error) so the function has a return path if no pair exists. The problem guarantees a solution, so this path shouldn’t be reached.
- If needed in your environment, import `List` from `typing`.

```python
from typing import List

class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers) - 1

        while left < right:
            total = numbers[left] + numbers[right]

            if total == target:
                return [left + 1, right + 1]
            elif total > target:
                right -= 1
            else:
                left += 1

        raise ValueError("No valid pair found")
```
"""