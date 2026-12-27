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