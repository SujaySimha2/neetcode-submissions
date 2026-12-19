class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashMap = {i: [] for i in set(nums)}
        for i_counter, i in enumerate(nums):
            hashMap[i].append(i_counter)
        for i_counter, i in enumerate(nums):
            diff = hashMap.get(target - i) 
            if diff:
                if i != target/2:
                    return [i_counter, diff[0]]
                else:
                    if len(diff) > 1:
                        return [i_counter, diff[1]]
"""
NOTE: AVOID USING dict.fromkeys()!
When a default value is passed to dict.fromkeys(), it gives each element the same object in memory. Thus, changing the value of one key changes that value for all others.
"""

"""
Your approach is actually quite reasonable! You're using a **hash map to store the indices of each number**, which is a valid way to solve Two Sum. However, there are a few things I'd change, particularly regarding efficiency, readability, and edge cases.

Let's break it down.

## **1. What's good about your approach?**

Your code:

```
hashMap = {i: [] for i in set(nums)}for i_counter, i in enumerate(nums):    hashMap[i].append(i_counter)
```

This is a good idea because:

- You use a dictionary for O(1) average-case lookups.
- You account for duplicate elements by storing multiple indices in a list.
- You avoid the naive O(n²) nested-loop approach.
- You correctly recognise that `nums[i] == target - nums[i]` requires two occurrences of the same number.

Your overall time complexity is **O(n)**, and your space complexity is **O(n)**.

That's already a good foundation.

## **2. Problems with your implementation**

### **Problem 1: Unnecessary distinction using&#x20;**`target/2`

You wrote:

```
if i != target/2:    return [i_counter, hashMap.get(target-i)[0]]else:    if len(hashMap.get(target-i)) > 1:        return [i_counter, hashMap.get(target-i)[1]]
```

This works for the basic Two Sum problem, but the distinction is unnecessarily complicated.

Consider:

```
nums = [3, 3]target = 6
```

Your code correctly returns `[0, 1]`.

However, consider:

```
nums = [3, 5, 3]target = 6
```

Your code returns `[0, 2]`, which is also correct.

The underlying issue is that you're checking whether the *value* is half the target rather than checking whether the index you're retrieving is different from the current index.

A more general condition would be:

```
if hashMap[target-i][0] != i_counter:
```

This directly addresses the actual requirement: the two indices must be different.

### **Problem 2:&#x20;**`get()`**&#x20;is being called repeatedly**

You have:

```
if hashMap.get(target-i):    if i != target/2:        return [i_counter, hashMap.get(target-i)[0]]
```

Instead, retrieve the result once:

```
complement_indices = hashMap.get(target-i)
```

This improves readability and avoids redundant dictionary lookups.

### **Problem 3: Unnecessary dictionary initialisation**

You initialise your dictionary using:

```
hashMap = {i: [] for i in set(nums)}
```

This is perfectly valid, but you could simplify the construction using:

```
hashMap = {}for index, num in enumerate(nums):    hashMap.setdefault(num, []).append(index)
```

Alternatively, your original implementation is fine if you prefer explicitly initialising all keys.

### **Problem 4: The&#x20;**`print()`**&#x20;statement**

```
print(hashMap)
```

Remove this before submitting to LeetCode. Debugging output is unnecessary and can clutter execution output.

## **3. My recommended modification of your approach**

If you want to retain your original strategy (storing every occurrence of each number), I'd write it like this:

```
class Solution:    def twoSum(self, nums: List[int], target: int) -> List[int]:        hashMap = {}        for index, num in enumerate(nums):            hashMap.setdefault(num, []).append(index)        for index, num in enumerate(nums):            complement = target - num            if complement in hashMap:                for complement_index in hashMap[complement]:                    if complement_index != index:                        return [index, complement_index]
```

This retains your original logic but makes the implementation more general.

## **4. But here's something worth learning: You don't need to store all indices!**

There's an even simpler solution.

Instead of constructing a dictionary containing every number and its indices, you can construct the dictionary as you traverse the array.

```
class Solution:    def twoSum(self, nums: List[int], target: int) -> List[int]:        hashMap = {}        for index, num in enumerate(nums):            complement = target - num            if complement in hashMap:                return [hashMap[complement], index]            hashMap[num] = index
```



O(n) time

O(n) space



**Why is this better?**

Suppose:

```
nums = [2, 7, 11, 15]target = 9
```

Here's what happens:

| Iteration | Number | Complement | Dictionary before insertion |
| --------- | ------ | ---------- | --------------------------- |
| 1         | 2      | 7          | `{}`                        |
| 2         | 7      | 2          | `{2: 0}`                    |

At the second iteration, we find `2` in the dictionary and immediately return `[0, 1]`.

Notice something important: **we only insert the current number after checking whether its complement exists.**

This automatically prevents an element from being paired with itself!

## **5. Final verdict**

| Criterion                 | Your approach | Optimised approach |
| ------------------------- | ------------- | ------------------ |
| Time complexity           | O(n)          | O(n)               |
| Space complexity          | O(n)          | O(n)               |
| Handles duplicates        | Yes           | Yes                |
| Handles negative numbers  | Yes           | Yes                |
| Handles same-number pairs | Yes           | Yes                |
| Implementation complexity | Higher        | Lower              |

Verdict: Good approach, but unnecessarily complicated.

One thing I'd particularly encourage you to understand is the difference between **storing all occurrences of a number** and **storing only the most recently encountered index**.

For Two Sum, the latter is sufficient because you only need one valid pair.

Your original solution demonstrates that you understand the core hash-map idea. The next step is learning to exploit the traversal itself to eliminate unnecessary storage and special cases.
"""