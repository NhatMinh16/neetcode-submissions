class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1] * len(nums)
        suffix = [1] * len(nums)
        left = 1
        right = len(nums) - 2
        while left < len(nums):
            prefix[left] = nums[left - 1] * prefix[left - 1]
            left += 1
        while right > -1:
            suffix[right] = nums[right + 1] * suffix[right + 1]
            right -= 1
        res = []
        for i in range(len(nums)):
            res.append(prefix[i] * suffix[i])
        return res
        