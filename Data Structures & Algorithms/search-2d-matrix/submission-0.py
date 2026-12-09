class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        m = len(matrix)
        n = len(matrix[0])

        left = 0
        right = m * n - 1

        while left <= right:
            mid = (left + right) // 2

            row = mid // n
            col = mid % n

            zahl = matrix[row][col]
            if zahl == target:
              return True 
            elif zahl > target:
              right = mid
              right -= 1
            else:
              left = mid 
              left += 1
        return False 
            
              