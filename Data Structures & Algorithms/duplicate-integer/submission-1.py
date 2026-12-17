class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashMap = dict.fromkeys(set(nums), 0)
        for num in nums:
            hashMap[num] += 1
        values = list(hashMap.values())
        if values != []:
            if max(values) > 1:
                return True
            else:
                return False
        else:
            return False

"""
Your approach is **correct**: you count each number, then check whether the largest count exceeds `1`.

Its time and space complexity are both **O(n)**, but it does more work and creates more data structures than needed:

- `set(nums)` is used to initialize a dictionary, then you count every value again.
- `list(hashMap.values())` creates another list just to call `max`.
- You can return as soon as you encounter a number you’ve already seen.

A simpler approach uses one set:

```python
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()

        for num in nums:
            if num in seen:
                return True
            seen.add(num)

        return False
```

This is also **O(n)** time and **O(n)** space, but it avoids counting values and can stop early when it finds a duplicate. It also naturally returns `False` for an empty array.
"""