class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        soln = []
        hashMap = {i: 0 for i in nums}
        for i in nums:
            hashMap[i] += 1
        for i in range(k):
            soln.append(max(hashMap, key=hashMap.get))
            hashMap.pop(max(hashMap, key=hashMap.get))
        return soln