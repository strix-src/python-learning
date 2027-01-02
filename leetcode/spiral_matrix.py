class Solution:
    def generateMatrix(self, n: int) -> list[list[int]]:
        num = 1
        a = [[0] * n for _ in range(n)]
        top, bottom, right, left = 0, n - 1, n - 1, 0
        while top <= bottom and left <= right:
            for col in range(left,right + 1):
                a[top][col] = num 
                num += 1
            for row in range(top + 1, bottom + 1):
                a[row][right] = num
                num += 1
            if  top < bottom and left < right:        
                for col in range(right - 1, left, -1):
                    a[bottom][col] = num 
                    num += 1
                for row in range(bottom, top, -1):
                    a[row][left] = num
                    num += 1
            top += 1
            bottom -= 1
            right -= 1
            left += 1
        return a 
