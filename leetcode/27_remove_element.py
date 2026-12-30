class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        stack_size = 0
        for i in range(len(nums)):
            if nums[i] != val:
                nums[stack_size] = nums[i]
                stack_size += 1
        return stack_size
