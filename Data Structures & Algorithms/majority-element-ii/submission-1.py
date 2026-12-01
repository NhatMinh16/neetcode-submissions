class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        count = defaultdict(int)

        for n in nums:
            count[n] += 1
        threshold = len(nums) // 3
        res = []
        for n in count:
            if count[n] > threshold:
                res.append(n)
        return res