class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        s = 0
        right, left = 0, 0
        ans = len(nums) + 1
        while right < len(nums):
            s += nums[right]
            right += 1
            while s >= target:
                ans = min(ans,right - left)
                s -= nums[left]
                left += 1
        if ans == len(nums) + 1:ans = 0
        return ans
