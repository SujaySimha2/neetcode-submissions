class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashMap = {i: [] for i in set(nums)}
        for i_counter, i in enumerate(nums):
            hashMap[i].append(i_counter)
        print(hashMap)
        for i_counter, i in enumerate(nums):
            if hashMap.get(target-i):
                if i != target/2:
                    return [i_counter, hashMap.get(target-i)[0]]
                else:
                    if len(hashMap.get(target-i)) > 1:
                        return [i_counter, hashMap.get(target-i)[1]]
                