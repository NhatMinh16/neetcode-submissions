class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        trusting_map = defaultdict(int)
        trusted_map = defaultdict(int)
        for trusting, trusted in trust:
            trusting_map[trusting] += 1
            trusted_map[trusted] += 1
        for i in range(1, n + 1):
            if trusting_map[i] == 0 and trusted_map[i] == n - 1:
                return i
        return -1