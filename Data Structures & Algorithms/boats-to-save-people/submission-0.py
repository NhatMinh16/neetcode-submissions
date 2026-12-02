class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        count = [0] * (max(people) + 1)

        for n in people:
            count[n] += 1
        
        people[:] = []

        for val, freq in enumerate(count):
            people.extend([val] * freq)
        
        l, r = 0, len(people) - 1
        count = 0
        while l <= r:
            if people[l] + people[r] <= limit:
                l += 1
            r -= 1
            count += 1
        return count