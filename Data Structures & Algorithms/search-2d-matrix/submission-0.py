class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        bot = len(matrix) - 1
        top = 0

        while top <= bot:
            mid = (top + bot) // 2
            if target < matrix[mid][0]:
                bot = mid - 1
            elif target > matrix[mid][-1]:
                top = mid + 1
            else: 
                break
        
        if top > bot:
            return False
        
        row = matrix[mid]
        lo = 0
        hi = len(row) - 1


        while lo <= hi:
            m =(lo+hi)//2
            if row[m] == target:
                return True
            elif row[m] < target:
                lo = m + 1
            else:
                hi = m - 1

        
        return False