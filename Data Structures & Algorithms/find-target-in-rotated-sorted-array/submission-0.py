class Solution:
    def search(self, nums: List[int], target: int) -> int:
        low = 0
        high = len(nums) - 1
        while low < high:
            mid = (low+high)//2
            if nums[mid] > nums[high]:
                low = mid + 1
            elif nums[mid] <= nums[high]:
                high = mid
        start = low
        print(start)
        if target >= nums[start] and target <= nums[-1]:
            low = start
            high = len(nums) - 1
        elif target >= nums[0] and target <= nums[start-1]:
            low = 0
            high = start - 1
        else:
            return -1
        while low <= high:
            mid = (low+high)//2
            if nums[mid] > target:
                high = mid - 1
            elif nums[mid] < target:
                low = mid + 1
            elif nums[mid] == target:
                return mid
        return -1