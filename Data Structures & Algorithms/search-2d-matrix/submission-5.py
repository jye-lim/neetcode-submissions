class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        s, e = 0, len(matrix) - 1
        l, r = 0, len(matrix[0]) - 1

        while s <= e:
            mid_row = (s + e) // 2
            if matrix[mid_row][0] <= target <= matrix[mid_row][-1]:
                break
            elif matrix[mid_row][0] < target:
                s = mid_row + 1
            else:
                e = mid_row - 1

        while l <= r:
            mid_idx = (l + r) // 2
            if matrix[mid_row][mid_idx] == target:
                return True
            elif matrix[mid_row][mid_idx] < target:
                l = mid_idx + 1
            else:
                r = mid_idx - 1
        
        return False