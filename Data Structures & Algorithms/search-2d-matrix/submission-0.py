class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l = []
        for i in matrix:
            l.extend(i)
        low = 0
        high = len(l) - 1
        while low <= high:
            mid = (low+high)//2
            if l[mid] < target:
                low = mid + 1
            elif l[mid] > target:
                high = mid - 1
            elif l[mid] == target:
                return True
        return False