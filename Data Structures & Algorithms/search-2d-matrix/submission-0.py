class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for row in matrix:
            if target > row[-1]:
                continue
            left , right = 0, len(row) - 1 
            while left <= right:
                mid = left + (right - left) // 2
                if target == row[mid]:
                    return True
                elif target > row[mid]:
                    left = mid + 1
                else:
                    right = mid - 1
        return False                
        