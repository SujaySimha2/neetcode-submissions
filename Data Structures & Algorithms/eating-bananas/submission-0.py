import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low = 1
        high = max(piles)
        while low <= high:
            speed = (low+high)//2
            time = 0
            for i in piles:
                time += math.ceil(i/speed)
            print(time)
            if time > h:
                low = speed+1
            elif time <= h:
                high = speed-1
        return low