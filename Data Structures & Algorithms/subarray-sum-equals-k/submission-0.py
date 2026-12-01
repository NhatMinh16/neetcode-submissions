class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = 0
        count = {0 : 1}
        prefix = 0
        for n in nums:
            prefix += n
            res += count.get(prefix - k, 0)
            count[prefix] = 1 + count.get(prefix, 0)
        return res