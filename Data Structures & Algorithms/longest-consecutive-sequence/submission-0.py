class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashMap = set(nums)
        soln = 0
        n = 0
        starts = []
        if hashMap:
            for i in hashMap:
                if i-1 not in hashMap:
                    starts.append(i)
            for i in starts:
                while i in hashMap:
                    n += 1
                    i += 1
                if n > soln:
                    soln = n
                n = 0
        else:
            return 0
        return soln
"""
Your approach is **correct** and meets the required **O(n) expected time**.

- Converting `nums` to a set removes duplicates and gives fast membership checks.
- A number is a sequence start only when `i - 1` is absent.
- You scan forward only from sequence starts, so each distinct number is visited at most once during the scans.

A few improvements:

- `list(hashMap)` is unnecessary; you can iterate over the set directly.
- `starts` is also unnecessary: you can scan each start as you find it.
- Remove `print(starts)`, which produces unwanted output.
- The separate empty-set branch can be avoided by initializing the answer to `0`.

```python
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        values = set(nums)
        longest = 0

        for num in values:
            if num - 1 not in values:
                length = 1
                while num + length in values:
                    length += 1
                longest = max(longest, length)

        return longest
```

**Complexity:** O(n) expected time and O(n) space, where `n` is the length of `nums`.
"""