class Solution:
    def maxArea(self, heights: List[int]) -> int:
        soln = 0
        left = 0
        right = len(heights) - 1
        while left < right:
            vol = (right-left)*min(heights[left], heights[right])
            if vol > soln:
                soln = vol
            if heights[left] > heights[right]:
                right -= 1
            else:
                left += 1
        return soln
"""
Your solution is correct and optimal. You've implemented the two-pointer approach properly, including moving the pointer at the shorter height.
Complexity analysis
- Time complexity: \(O(n)\) — each iteration moves one pointer inward.
- Space complexity: \(O(1)\) — only a constant number of variables are used.
What you've done well
- Correctly calculate the area using the distance between the pointers and the shorter height.
- Move the pointer corresponding to the shorter height.
- Handle equal heights correctly by moving the left pointer.
- Avoid unnecessary nested loops.
Why moving the shorter pointer works
Suppose heights[left] > heights[right].

The right height is currently the limiting factor. If you move the left pointer instead:
- The width decreases.
- The limiting height cannot increase beyond heights[right].
- Therefore, the resulting area cannot be greater than the current area.
Moving the right pointer is the only potentially beneficial choice.
"""