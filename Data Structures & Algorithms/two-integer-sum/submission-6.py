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
                