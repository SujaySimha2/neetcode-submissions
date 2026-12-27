class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        soln = []
        for i_c, i in enumerate(nums):
            if i_c != 0 and i == nums[i_c-1]:
                continue
            if i > 0:
                break
            left = i_c + 1
            right = len(nums) - 1
            while left < right:
                if nums[left] + nums[right] == -i:
                    soln.append([i, nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1
                else:
                    if nums[left] + nums[right] > -i:
                        right -= 1
                    else:
                        left += 1
        return soln
