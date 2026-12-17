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