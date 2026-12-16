class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        R_L, R_R = 0, len(matrix) - 1
        target_row = None
        while R_L <= R_R:
            mid = R_L + (R_R - R_L) // 2
            if target >= matrix[mid][0] and target <= matrix[mid][-1]:
                target_row = matrix[mid]
                break
            elif matrix[mid][0] > target:
                R_R = mid-1
            elif matrix[mid][-1] < target:
                R_L = mid+1
            
        if not target_row:
            return False

        L, R = 0, len(target_row) - 1
        while L <= R:
            mid = L + (R - L) // 2
            if target_row[mid] == target:
                return True
            elif target_row[mid] > target:
                R = mid-1
            elif target_row[mid] < target:
                L = mid+1
        return False