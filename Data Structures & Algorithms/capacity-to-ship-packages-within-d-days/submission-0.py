class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l, r = max(weights), sum(weights)
        res = r

        def canShip(cap):
            count, currCap = 1, cap
            for weight in weights:
                if currCap - weight < 0:
                    count += 1
                    currCap = cap
                currCap -= weight
            return count <= days

        while l <= r:
            m = (l+r) // 2
            if canShip(m):
                res = min(res, m)
                r = m - 1
            else:
                l = m + 1
        return res