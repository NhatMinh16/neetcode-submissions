class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxHeap = [-stone for stone in stones]

        heapq.heapify(maxHeap)
        while len(maxHeap) > 1:
            first = heapq.heappop(maxHeap)
            second = heapq.heappop(maxHeap)
            if first == second:
                continue
            heapq.heappush(maxHeap, first - second)
        return -maxHeap[0] if len(maxHeap) == 1 else 0