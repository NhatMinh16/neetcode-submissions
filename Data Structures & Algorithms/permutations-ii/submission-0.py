class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res = []
        perm = []
        count = {}
        for n in nums:
            count[n] = count.get(n, 0) + 1
        
        def backtrack():
            if len(perm) == len(nums):
                res.append(perm.copy())
                return
            for n in count:
                if count[n] > 0:
                    perm.append(n)
                    count[n] -= 1
                    backtrack()
                    perm.pop()
                    count[n] += 1
        backtrack()
        return res

                