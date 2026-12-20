class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        res = []
        nums = [num for num in range(1, n + 1)]
        def backtrack(start, subset):
            if len(subset) == k:
                res.append(subset.copy())
                return
            for i in range(start, len(nums)):
                subset.append(nums[i])
                backtrack(i + 1, subset)
                subset.pop()
        backtrack(0, [])
        return res
            