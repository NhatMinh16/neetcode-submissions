class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numbers = set(nums)
        best = 0
        for num in numbers:
            if num - 1 in numbers:
                continue
            else:
                count = 1
                current = num
                while True:
                    if current + 1 in numbers:
                        count += 1
                    else:
                        break
                    current += 1
                best = max(count, best)
        return best