class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        def backtrack(index, subset, total):
            if total == target:
                res.append(subset.copy())
                return
            if index >= len(nums) or total > target:
                return
            
            subset.append(nums[index])
            backtrack(index, subset, total + nums[index])
            subset.pop()
            backtrack(index + 1, subset, total) 
        backtrack(0, [], 0)
        return res         
            