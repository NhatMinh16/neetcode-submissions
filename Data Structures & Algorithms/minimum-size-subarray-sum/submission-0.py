class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        count = 0
        total = 0
        best = float("inf")
        l = 0
        for r in range(len(nums)):
            total += nums[r]
            while total >= target:
                best = min(best, r - l + 1)
                total -= nums[l]
                l += 1
        if best == float("inf"):
            return 0
        return best