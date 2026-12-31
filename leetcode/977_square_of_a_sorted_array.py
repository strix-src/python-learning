class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        p = len(nums)
        num = [0] * p
        a, b, c = 0, p - 1, p - 1
        while a <= b:
            if abs(nums[a]) <= abs(nums[b]):
                num[c] = nums[b] * nums[b]
                b -= 1
            else:
                num[c] = nums[a] * nums[a]
                a += 1
            c -= 1
        return num
