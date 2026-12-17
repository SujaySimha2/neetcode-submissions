class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        soln = []
        hashMap = {i: 0 for i in nums}
        for i in nums:
            hashMap[i] += 1
        buckets = [[] for _ in range(max(hashMap.values())+1)]
        for i, j in hashMap.items():
            buckets[j].append(i)
        
        for i in range(len(buckets)-1, 0, -1):
            for j in buckets[i]:
                soln.append(j)
                if len(soln) == k:
                    return soln
        print(hashMap)
        return soln